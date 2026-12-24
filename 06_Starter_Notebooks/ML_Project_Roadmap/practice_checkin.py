# Bike Sharing check-in support. Teacher-provided utility; not a student exercise.
# Keep the # PRACTICE: ... label in each task cell.
from datetime import datetime, timedelta, timezone
from pathlib import Path
import hashlib, json, re, time, uuid

TZ = timezone(timedelta(hours=8))
ML_TARGET_SECONDS = 20 * 60
WEEK_TARGET_DAYS = 5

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
    txt(.35,y-.22,"Recorded attempts ≠ verified correctness. Time includes idle time unless deducted.",8.4,"#53697A")
    fig.savefig(path,dpi=165,facecolor=fig.get_facecolor());plt.close(fig)
    return path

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

def start_practice(student_id, persist_drive=True, storage=None, account_key=None):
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
                       "persistent":persistent,"closed":False,"account_key":account_key}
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
                "account_alias":session.get("account_key","")[:8] if session.get("account_key") else ""}
        entries.append(record)
        _save_log(_practice_log,entries)
    session["closed"]=True
    path=Path(f"bike_sharing_checkin_{record['date']}_{session['id'][:8]}.png")
    _draw_report(record,entries,path,persistent=session["persistent"])
    display(Image(filename=str(path)))
    print("Saved:",path.resolve())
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


def start():
    """Start from a notebook action cell, retaining the same runtime identity."""
    global _practice_identity, _practice_storage
    if globals().get("_practice_session") and not _practice_session.get("closed"):
        print("Practice already started; timer preserved.")
        return
    if "_practice_identity" not in globals():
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
                   account_key=_practice_identity["key"])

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
