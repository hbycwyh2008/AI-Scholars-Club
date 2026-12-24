# Bike Sharing check-in support. Teacher-provided utility; not a student exercise.
# Keep the # PRACTICE: ... label in each task cell.
#
# 网站同步 / Website sync (morganwangai.com AI Practice Lab):
#   - 网页端点击「开始练习」获得 10 分钟有效的一次性配对码；
#   - Colab 的 Start Practice 单元格提示输入配对码，换取 8 小时有效的短期会话凭证；
#   - 凭证只保存在当前 Colab 运行时内存中，不写入 Drive、不写入日志、不包含密码；
#   - 生成学习报告时自动把本次练习记录上传到网站（幂等：同一 session_id 重试不会重复）；
#   - 上传失败（断网 / 凭证过期）不影响本地报告与 PNG 图片；恢复后运行 practice.sync_pending() 重试。
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib import request as _urlrequest
from urllib.error import HTTPError, URLError
import hashlib, json, os, re, time, uuid

TZ = timezone(timedelta(hours=8))
ML_TARGET_SECONDS = 20 * 60
WEEK_TARGET_DAYS = 5

DEFAULT_PROJECT_ID = "bike_sharing_regression"
DEFAULT_SITE_URL = "https://morganwangai.com"

def _now():
    return datetime.now(TZ)

def _load_log(path):
    if not path.exists():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise ValueError("Invalid check-in history; keep the file and ask your teacher.")
    return data

def _save_log(path, entries):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(entries, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(path)

def _collect_activities(history):
    items = {}
    for source in history:
        lines = source.splitlines()
        if not lines or not lines[0].startswith("# PRACTICE: "):
            continue
        # Running an unfilled TODO/comment-only cell is not evidence of coding.
        if not any(line.strip() and not line.lstrip().startswith("#") for line in lines[1:]):
            continue
        parts = lines[0][len("# PRACTICE: "):].split(" | ", 1)
        if len(parts) == 2:
            key = (parts[0], parts[1])
            items[key] = None
    return [{"stage": stage, "task": task} for stage, task in items]

def _last_activity(history):
    for source in reversed(history):
        result = _collect_activities([source])
        if result:
            return result[0]
    return None

def _weekly(entries, date):
    monday = date - timedelta(days=date.weekday())
    days = [monday + timedelta(days=i) for i in range(7)]
    totals = {}
    for d in days:
        # A session contributes only when there is a tagged attempt or a self-reported activity.
        totals[d.isoformat()] = sum(
            int(item["practice_seconds"]) for item in entries
            if item.get("date")==d.isoformat() and item.get("activities")
        )
    count = sum(seconds >= ML_TARGET_SECONDS for seconds in totals.values())
    return days, totals, count

def _duration(seconds):
    return f"{seconds//60}m {seconds%60:02d}s"

def _website_badge(entry, *, demo=False):
    info = entry.get("website") or {}
    if demo:
        return "DEMO — not uploaded", False
    if info.get("uploaded"):
        server_id = info.get("server_session_id")
        return "Synced to website" + (f" · #{server_id}" if server_id else ""), True
    if info.get("attempted"):
        if info.get("reason") == "token_expired":
            return "Website link expired — run practice.sync_pending()", False
        return "Website upload pending — run practice.sync_pending()", False
    return "Local only — not linked to website", False

def _draw_report(entry, entries, path, *, demo=False, persistent=True):
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyBboxPatch
    import textwrap
    day = datetime.fromisoformat(entry["finished_at"]).date()
    days, totals, count = _weekly(entries, day)
    today_total = totals[day.isoformat()]
    # Combine all practice attempts today, including repeated sessions without duplicate task labels.
    unique = {}
    for item in entries:
        if item.get("date") == day.isoformat():
            for activity in item.get("activities", []):
                unique[(activity["stage"], activity["task"])] = activity
    activities = list(unique.values())
    stage = entry.get("current_stage") or "No recorded task"
    # Dynamic height ensures every activity remains visible.
    lines=[]
    for item in activities:
        task=item["task"] + (" (self-reported)" if item.get("self_reported") else "")
        lines.extend(textwrap.wrap(task,width=59,break_long_words=True) or [""])
    if not lines:
        lines=["No tagged programming attempt recorded."]
    height=max(8.9, 7.8 + .37*len(lines))
    fig=plt.figure(figsize=(8,height),facecolor="#F4F7FA")
    ax=fig.add_axes([0,0,1,1]);ax.set_axis_off()
    def box(x,y,w,h,c,r=.10):
        ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f"round,pad=0,rounding_size={r}",
                    transform=ax.transData,facecolor=c,linewidth=0))
    ax.set_xlim(0,8); ax.set_ylim(0,height)
    def txt(x,y,s,size=11,c="#17364D",bold=False,ha="left"):
        ax.text(x,y,s,fontsize=size,color=c,fontweight="bold" if bold else "normal",
                ha=ha,va="center")
    top=height-.35
    box(.32,top-1.25,7.36,1.25,"#17364D",.12)
    txt(.57,top-.22,"AI SCHOLARS CLUB  /  DAILY ML PRACTICE",9,"#9DDED3",True)
    txt(.57,top-.58,"Bike Sharing Check-in",22,"white",True)
    name = entry["student"][:26]
    if any(ord(c)>127 for c in name):
        from matplotlib import font_manager, ft2font
        selected_font = None
        for font in font_manager.fontManager.ttflist:
            if not any(x in font.name for x in ("CJK","Han","WenQuanYi","SimHei","YaHei","DejaVu","Noto Sans")):
                continue
            try:
                chars = ft2font.FT2Font(font.fname).get_charmap()
                if all(ord(c) in chars for c in name):
                    selected_font=font_manager.FontProperties(fname=font.fname, size=11)
                    break
            except Exception:
                continue
        if selected_font:
            ax.text(.57,top-.98,name,va="center",color="white",fontproperties=selected_font)
        else:
            alias=entry.get("account_alias") or hashlib.sha256(name.encode()).hexdigest()[:8]
            txt(.57,top-.98,"Account / ID: "+alias,11,"white",True)
    else:
        txt(.57,top-.98,name,11,"white",True)
    txt(7.43,top-.98,day.isoformat()+"  UTC+8",10,"#D8EAEE",False,"right")
    y=top-1.54
    box(.32,y-1.08,3.51,1.08,"#FFFFFF")
    box(4.04,y-1.08,3.64,1.08,"#FFFFFF")
    txt(.55,y-.22,"THIS SESSION",9,"#53697A",True)
    txt(.55,y-.59,_duration(entry["practice_seconds"]),24,"#145A58",True)
    start=datetime.fromisoformat(entry["started_at"]).strftime("%H:%M")
    end=datetime.fromisoformat(entry["finished_at"]).strftime("%H:%M")
    txt(.55,y-.89,f"{start}–{end}  |  elapsed minus breaks",8.5,"#53697A")
    txt(4.28,y-.22,"TODAY'S ML TOTAL",9,"#53697A",True)
    txt(4.28,y-.59,_duration(today_total),24,"#145A58",True)
    txt(4.28,y-.89,"20-minute goal: "+("Met" if today_total>=ML_TARGET_SECONDS else "Not yet"),9,"#53697A")
    y-=1.34
    box(.32,y-.77,7.36,.77,"#E5EEEF")
    txt(.55,y-.20,"LATEST PRACTICED STAGE",9,"#53697A",True)
    txt(.55,y-.50,stage[:54],14,"#145A58",True)
    y-=1.08
    txt(.36,y,"TODAY'S ACTIVITIES     /     "+str(len(activities))+" unique tasks attempted",10,"#53697A",True)
    y-=.26
    for line in lines:
        box(.32,y-.32,7.36,.31,"#FFFFFF",.05)
        txt(.53,y-.165,line,11)
        y-=.37
    y-=.14
    box(.32,y-1.65,7.36,1.65,"#FFFFFF")
    txt(.55,y-.23,"THIS WEEK  /  ML PRACTICE",10,"#53697A",True)
    txt(.55,y-.61,f"{count} / {WEEK_TARGET_DAYS} days",22,"#145A58",True)
    txt(7.43,y-.61,"Goal: 20 min/day · 5 days/week",9,"#53697A",False,"right")
    for i,d in enumerate(days):
        xx=.63+i*1.00
        seconds=totals[d.isoformat()]
        done=seconds>=ML_TARGET_SECONDS
        bg="#16857A" if done else "#EEF1F4"
        fg="white" if done else "#53697A"
        box(xx,y-1.36,.81,.48,bg,.08)
        txt(xx+.405,y-1.01,d.strftime("%a"),10,fg,True,"center")
        txt(xx+.405,y-1.22,f"{seconds//60}m" if seconds else "—",9,fg,False,"center")
        if d==day:
            txt(xx+.405,y-1.50,"TODAY",7,"#145A58",True,"center")
    y-=1.90
    txt(.35,y,"DEMO — illustrative time & history, not a student submission" if demo else
        ("History: saved locally or in Drive" if persistent else "History: temporary runtime only; week may be incomplete"),
        9,"#456175",True)
    badge, ok = _website_badge(entry, demo=demo)
    txt(7.65,y,badge,8.2,"#145A58" if ok else "#53697A",True,"right")
    txt(.35,y-.22,"Recorded attempts ≠ verified correctness. Time includes idle time unless deducted.",8.4,"#53697A")
    fig.savefig(path,dpi=165,facecolor=fig.get_facecolor()); plt.close(fig)
    return path

# ---------------------------------------------------------------------------
# Website sync (morganwangai.com AI Practice Lab). Memory-only short-lived token.
# ---------------------------------------------------------------------------

class WebsiteError(Exception):
    def __init__(self, status, body):
        super().__init__(f"website HTTP {status}")
        self.status = int(status)
        self.body = body if isinstance(body, dict) else {}

def _site_url():
    return (os.environ.get("AI_PRACTICE_SITE_URL") or DEFAULT_SITE_URL).rstrip("/")

def _api_post(path, payload, token=None, timeout=12):
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    headers = {"Content-Type": "application/json; charset=utf-8", "Accept": "application/json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    req = _urlrequest.Request(_site_url() + path, data=data, method="POST", headers=headers)
    try:
        with _urlrequest.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8", "replace")
            return int(resp.status), (json.loads(raw) if raw.strip() else {})
    except HTTPError as exc:
        raw = exc.read().decode("utf-8", "replace")
        try:
            body = json.loads(raw) if raw.strip() else {}
        except ValueError:
            body = {"detail": raw[:200]}
        raise WebsiteError(exc.code, body) from None

def _website_session_ready():
    """Return the in-memory website session, or None if absent / locally expired."""
    session = globals().get("_website_session")
    if not session:
        return None
    try:
        if datetime.fromisoformat(session["expires_at"]) <= _now():
            globals()["_website_session"] = None
            return None
    except Exception:
        pass
    return session

def link_website(code=None, *, prompt=True, resync=True):
    """Exchange a one-time pairing code from the website for an 8-hour in-memory Colab session.

    The token lives only in this runtime's memory: never written to Drive, never saved in the log.
    """
    global _website_session
    if code is None and prompt:
        code = input("配对码 / Pairing code: ").strip()
    code = "".join(str(code or "").split()).strip()
    if not code:
        print("未输入配对码：继续仅本地记录（报告保留在 Drive / 当前运行时）。")
        return None
    try:
        status, body = _api_post("/api/v1/ai-practice/colab/pair", {"code": code})
    except WebsiteError as exc:
        detail = exc.body.get("detail") or f"HTTP {exc.status}"
        print("配对失败 / Pairing failed:", detail)
        return None
    except (URLError, OSError, TimeoutError) as exc:
        print("无法连接网站 / Website unreachable:", exc)
        print("可继续本地练习；网络恢复后重新运行 practice.link_website() 并输入新的配对码。")
        return None
    if not (200 <= status < 300) or not body.get("token"):
        print("配对失败 / Pairing failed:", body.get("detail") or status)
        return None
    _website_session = {
        "token": body["token"],
        "expires_at": body.get("expires_at", ""),
        "student": body.get("student") or {},
        "site": _site_url(),
        "scope": body.get("scope", ""),
    }
    student = _website_session["student"]
    print("已关联网站账号 / Linked:", student.get("name", ""), f"(凭证有效期至 {body.get('expires_at', '')}，仅保存在当前运行时内存)")
    if resync:
        sync_pending()
    return _website_session

def _record_payload(record):
    activities = [
        {
            "stage": str(item.get("stage") or ""),
            "task": str(item.get("task") or ""),
            "self_reported": bool(item.get("self_reported", False)),
        }
        for item in (record.get("activities") or [])
        if item.get("stage") and item.get("task")
    ]
    return {
        "project_id": record.get("project_id") or DEFAULT_PROJECT_ID,
        "client_session_id": record["session_id"],
        "started_at": record["started_at"],
        "finished_at": record["finished_at"],
        "elapsed_seconds": int(record.get("elapsed_seconds", 0)),
        "break_seconds": int(record.get("break_seconds", 0)),
        "activities": activities[:100],
        "current_stage": str(record.get("current_stage") or ""),
    }

def _colab_post_with_retry(path, payload, retries=3, backoff=(1.5, 4.0)):
    """POST to a Colab endpoint with bounded retries; never raises for network errors."""
    had_session = bool(globals().get("_website_session"))
    session = _website_session_ready()
    if session is None:
        return {"uploaded": False, "reason": "token_expired" if had_session else "not_linked",
                "retryable": bool(had_session), "attempted": True}
    last_error = "network"
    for attempt in range(1, retries + 1):
        try:
            status, body = _api_post(path, payload, token=session["token"])
        except WebsiteError as exc:
            status, body = exc.status, exc.body
        except (URLError, OSError, TimeoutError) as exc:
            last_error = f"{type(exc).__name__}: {exc}"
        else:
            if 200 <= status < 300:
                checkin = body.get("checkin") or {}
                return {
                    "uploaded": True,
                    "duplicate": bool(body.get("duplicate")),
                    "server_session_id": checkin.get("id"),
                    "synced_at": _now().isoformat(timespec="seconds"),
                    "attempted": True,
                }
            if status == 401:
                globals()["_website_session"] = None
                print("网站会话凭证已过期。请到网站重新获取配对码后运行 practice.link_website()，再运行 practice.sync_pending()。")
                return {"uploaded": False, "reason": "token_expired", "retryable": True, "attempted": True}
            if status in (400, 403, 404, 409, 422):
                detail = body.get("detail") or f"HTTP {status}"
                print("网站拒绝了本次上传 / Upload rejected:", detail)
                return {"uploaded": False, "reason": f"rejected_{status}",
                        "message": str(detail), "retryable": False, "attempted": True}
            last_error = f"HTTP {status}: {body.get('detail', '')}"
        if attempt < retries:
            time.sleep(backoff[min(attempt - 1, len(backoff) - 1)])
    print("上传未完成（网络/服务器暂时不可用），本地记录已保留；稍后运行 practice.sync_pending() 重试（不会重复记录）。")
    return {"uploaded": False, "reason": "network", "message": last_error, "retryable": True, "attempted": True}

def _sync_record(record, session):
    """Upload one finished record if this session was linked to a website account."""
    info = record.get("website") or {}
    if info.get("uploaded"):
        return info
    linked_student = (session or {}).get("website_student")
    if not linked_student:
        if not info.get("attempted"):
            record["website"] = {"uploaded": False, "reason": "not_linked", "attempted": False}
        return record["website"]
    ws = _website_session_ready()
    if ws is not None and (ws.get("student") or {}).get("name") != linked_student:
        # A different account was linked in this runtime — never upload someone else's session.
        record["website"] = {"uploaded": False, "reason": "account_changed", "attempted": False}
        return record["website"]
    result = _colab_post_with_retry("/api/v1/ai-practice/colab/checkins", _record_payload(record))
    result["attempted"] = True
    record["website"] = result
    return result

def sync_pending():
    """Retry uploading finished sessions whose earlier website upload failed (idempotent)."""
    if not globals().get("_practice_log") or not Path(_practice_log).exists():
        print("还没有练习记录 / No practice log yet.")
        return {"uploaded": 0, "pending": 0}
    entries = _load_log(_practice_log)
    changed = uploaded = pending = 0
    for entry in entries:
        info = entry.get("website") or {}
        if info.get("uploaded") or not info.get("attempted"):
            continue
        result = _colab_post_with_retry("/api/v1/ai-practice/colab/checkins", _record_payload(entry))
        result["attempted"] = True
        entry["website"] = result
        changed += 1
        if result.get("uploaded"):
            uploaded += 1
        else:
            pending += 1
        if result.get("reason") == "token_expired":
            break
    if changed:
        _save_log(_practice_log, entries)
    print(f"网站同步 / Website sync: uploaded={uploaded}, still pending={pending}")
    return {"uploaded": uploaded, "pending": pending}

def prepare_practice_storage(persist_drive=True):
    root=Path.cwd()/".ai_scholars_checkins"
    persistent=True
    try:
        from google.colab import drive
    except ImportError:
        pass
    else:
        if persist_drive:
            drive.mount("/content/drive")
            root=Path("/content/drive/MyDrive/AI_Scholars_Club/checkins")
            if not root.parent.parent.is_dir():
                raise RuntimeError("Drive unavailable. Reconnect or choose temporary mode.")
        else:
            persistent=False
            print("Temporary Colab storage: weekly history may reset with the runtime.")
    root.mkdir(parents=True,exist_ok=True)
    return root,persistent

def start_practice(student_id, persist_drive=True, storage=None, account_key=None, project_id=None):
    from IPython import get_ipython
    global _practice_session, _practice_log
    if globals().get("_practice_session") and not _practice_session.get("closed"):
        print("Practice already started; timer preserved.")
        return
    student_id=" ".join(str(student_id).split())
    if not student_id:
        raise ValueError("Enter your English name or classroom ID.")
    root,persistent=storage if storage is not None else prepare_practice_storage(persist_drive)
    key=account_key or hashlib.sha256(student_id.encode()).hexdigest()[:16]
    _practice_log=root/f"{key}_bike_sharing.json"
    _load_log(_practice_log)  # Fail early instead of silently resetting history.
    history=get_ipython().history_manager.input_hist_raw
    _practice_session={"id":uuid.uuid4().hex,"student":student_id,"start":_now(),
                       "monotonic_start":time.monotonic(),"history_start":len(history),
                       "persistent":persistent,"closed":False,"account_key":account_key,
                       "project_id": project_id or globals().get("_website_project") or DEFAULT_PROJECT_ID,
                       "website_student": None}
    print("Practice started:",_practice_session["start"].strftime("%Y-%m-%d %H:%M:%S UTC+8"))
    print("Work through today's tasks; keep the PRACTICE tags. Click Generate Learning Report at any checkpoint when done.")

def finish_practice(break_minutes=0, additional_activity="", *, download=True):
    from IPython import get_ipython
    from IPython.display import display, Image
    global _practice_session
    session=globals().get("_practice_session")
    if not session:
        raise RuntimeError("Click the Start Practice button before practising.")
    entries=_load_log(_practice_log)
    record=next((e for e in entries if e["session_id"]==session["id"]),None)
    if record is None:
        ended=_now()
        elapsed=max(0,int(time.monotonic()-session["monotonic_start"]))
        break_seconds=round(float(break_minutes)*60)
        if not 0<=break_seconds<=elapsed:
            raise ValueError("Break minutes must be nonnegative and no longer than this session.")
        history=get_ipython().history_manager.input_hist_raw[session["history_start"]:]
        activities=_collect_activities(history)
        last=_last_activity(history)
        if additional_activity.strip():
            activities.append({"stage":"Self-reported activity","task":additional_activity.strip()[:180],"self_reported":True})
        record={"session_id":session["id"],"student":session["student"],"date":ended.date().isoformat(),
                "started_at":session["start"].isoformat(),"finished_at":ended.isoformat(),
                "elapsed_seconds":elapsed,"break_seconds":break_seconds,
                "practice_seconds":elapsed-break_seconds,"activities":activities,
                "current_stage":last["stage"] if last else ("Self-reported activity" if additional_activity.strip() else None),
                "account_alias":session.get("account_key","")[:8] if session.get("account_key") else "",
                "project_id":session.get("project_id") or DEFAULT_PROJECT_ID}
        entries.append(record)
        _save_log(_practice_log,entries)
    try:
        previous = record.get("website")
        _sync_record(record, session)
        if record.get("website") != previous:
            _save_log(_practice_log,entries)
    except Exception as exc:  # sync must never block the local report
        record["website"]={"uploaded":False,"reason":"sync_error","message":str(exc),"attempted":True}
        _save_log(_practice_log,entries)
        print("网站同步出现异常（本地记录已保留）:", exc)
    session["closed"]=True
    path=Path(f"bike_sharing_checkin_{record['date']}_{session['id'][:8]}.png")
    _draw_report(record,entries,path,persistent=session["persistent"])
    display(Image(filename=str(path)))
    print("Saved:",path.resolve())
    ws=record.get("website") or {}
    if ws.get("uploaded"):
        print("已同步到网站 / Synced to website · session #%s%s" % (
            ws.get("server_session_id"), " (duplicate retry, no duplicate row)" if ws.get("duplicate") else ""))
    elif ws.get("reason") == "not_linked":
        print("未关联网站账号：仅本地记录。如需同步，请在网站获取配对码后运行 practice.link_website()。")
    elif ws.get("attempted"):
        print("网站上传未完成（%s）。稍后运行 practice.sync_pending() 重试。" % (ws.get("reason") or "pending"))
    if download:
        try:
            from google.colab import files
        except ImportError:
            pass
        else:
            files.download(str(path))
    return path

def get_colab_identity():
    """Read only the authorized Google Drive display name and a hashed account key."""
    try:
        from google.colab import auth
    except ImportError:
        return None
    try:
        import google.auth
        from googleapiclient.discovery import build
        from google.oauth2.credentials import Credentials as GoogleUserCredentials
        def lookup():
            credentials,_=google.auth.default()
            if not isinstance(credentials, GoogleUserCredentials):
                raise ValueError("Google user credentials are required.")
            service=build("drive","v3",credentials=credentials,cache_discovery=False)
            user=service.about().get(fields="user(displayName,permissionId)").execute().get("user",{})
            name=user.get("displayName","").strip()
            uid=user.get("permissionId","").strip()
            if not name or not uid:
                raise ValueError("Google account profile unavailable.")
            return {"name":name,"key":hashlib.sha256(("google:"+uid).encode()).hexdigest()[:16]}
        try:
            return lookup()
        except Exception:
            print("Optional Google authorization: read your account display name to label check-ins.")
            auth.authenticate_user()
            return lookup()
    except Exception:
        print("Google name unavailable. You may use an English name or classroom ID instead.")
        return None


def start(project_id=None, *, link=True):
    """Start from a notebook action cell, retaining the same runtime identity.

    link=False (teacher / local-only notebooks) never prompts for a pairing code.
    """
    global _practice_identity, _practice_storage, _website_project
    if globals().get("_practice_session") and not _practice_session.get("closed"):
        print("Practice already started; timer preserved.")
        return
    if not globals().get("_website_project"):
        _website_project = project_id or os.environ.get("AI_PRACTICE_PROJECT_ID") or DEFAULT_PROJECT_ID
    elif project_id:
        _website_project = project_id
    website = _website_session_ready() if link else None
    if link and website is None:
        print("想把这练习同步到网站（老师可查看进度）？请先登录 https://morganwangai.com/next/student/ai-practice 点击「开始练习」获取配对码。")
        if globals().get("_practice_identity") is None:
            try:
                link_website()
            except (EOFError, KeyboardInterrupt):
                print("已跳过网站连接。")
            website = _website_session_ready()
        else:
            print("已保留本运行时的本地身份；如需关联网站，可运行 practice.link_website()。")
    elif not link:
        print("本地模式 / Local-only mode：本次练习不会上传统计到网站。")
    if website is not None:
        student = website.get("student") or {}
        _practice_identity = {"name": student.get("name") or "Student", "key": None}
    if "_practice_identity" not in globals() or _practice_identity is None:
        identity = get_colab_identity()
        if identity is None:
            name = input("Classroom name / ID (Google display name unavailable): ").strip()
            if not name:
                print("No ID entered. Run Start Practice again.")
                return
            identity = {"name": name, "key": None}
        _practice_identity = identity
    if "_practice_storage" not in globals():
        _practice_storage = prepare_practice_storage(True)
    print("Student:", _practice_identity["name"])
    start_practice(_practice_identity["name"], storage=_practice_storage,
                   account_key=_practice_identity["key"], project_id=_website_project)
    if website is not None:
        _practice_session["website_student"] = (_website_session.get("student") or {}).get("name")
        print("网站账号已连接：本次练习结束时将自动上传打卡记录（凭证仅保存在当前运行时内存）。")
    else:
        print("当前为本地模式：不会上传统计到网站。")

def report(break_minutes=0, additional_activity=""):
    """Generate a visible report directly at any report action cell."""
    if not globals().get("_practice_session"):
        print("Click the Run button next to Start Practice first. / 请先点击开始练习。")
        return
    from IPython.display import display, FileLink
    path = finish_practice(break_minutes, additional_activity, download=False)
    display(FileLink(str(path)))
    try:
        from google.colab import files
    except ImportError:
        pass
    else:
        try:
            files.download(str(path))
        except Exception:
            print("Automatic download unavailable. Save the image from the report above or the Files pane.")
    return path
