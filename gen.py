#!/usr/bin/env python3
# ITIL 4 Managing Professional (MP) practice exam generator
# 60 Q across the 4 MP modules; original questions.
import random
from collections import Counter
from _bal import balance

DOMAINS = {
  "C":"Create, Deliver & Support",
  "S":"Drive Stakeholder Engagement",
  "H":"High-velocity IT",
  "P":"Direct, Plan & Improve"
}

# Each tuple: (domain, question, o0, o1, o2, o3, correctIndex, explanation)
Q_raw = [
 # ===== C: Create, Deliver & Support (15) =====
 ("C","The 'shift left' concept in CDS means:",
  "Involving support earlier in the value stream to prevent defects",
  "Moving work to production faster",
  "Outsourcing support",
  "Closing tickets quickly",0,
  "Shift left = early quality/Support involvement."),
 ("C","A value stream in ITIL 4 is:",
  "The series of steps an organization uses to create and deliver value",
  "A list of incidents",
  "A change calendar",
  "A financial report",0,
  "Value stream = steps to deliver value."),
 ("C","The purpose of a service desk is to:",
  "Provide a single point of contact for users and enable value",
  "Approve changes",
  "Manage suppliers",
  "Write code",0,
  "Service desk = single point of contact."),
 ("C","Technical debt refers to:",
  "The implied cost of rework from choosing an easy solution now",
  "A paid support contract",
  "A hardware lease",
  "A training budget",0,
  "Tech debt = future rework cost."),
 ("C","Information and technology in the four dimensions supports:",
  "The value streams and processes with data, knowledge and tooling",
  "Only finance",
  "Only HR",
  "Only marketing",0,
  "Information/tech is a key dimension."),
 ("C","The 'customer' and 'user' in ITIL are:",
  "The customer funds/defines need; the user consumes the service",
  "Always the same person",
  "Always external",
  "Never defined",0,
  "Customer vs user distinction."),
 ("C","A known error is:",
  "A problem with a documented root cause and workaround",
  "An unknown incident",
  "A change request",
  "A new service",0,
  "Known error = diagnosed with workaround."),
 ("C","The value chain activity 'obtain/build' is about:",
  "Ensuring components are available to meet service requirements",
  "Selling services",
  "Resolving incidents",
  "Hiring staff",0,
  "Obtain/build = get components ready."),
 ("C","A workqueue in CDS helps by:",
  "Visualizing and prioritizing work flowing through a team",
  "Hiding work",
  "Removing SLA",
  "Skipping tests",0,
  "Workqueues manage flow."),
 ("C","The 'cost of poor quality' includes:",
  "Rework, failures and lost reputation from defects",
  "Training only",
  "Tooling only",
  "Salaries",0,
  "Poor quality has real cost."),
 ("C","An incident is best defined as:",
  "An unplanned interruption or reduction in service quality",
  "A planned change",
  "A new requirement",
  "A project",0,
  "Incident = disruption/quality drop."),
 ("C","The value chain activity 'deliver and support' is about:",
  "Ensuring services are delivered and supported per agreed specs",
  "Designing strategy",
  "Negotiating contracts",
  "Decommissioning",0,
  "Deliver/support = operate services."),
 ("C","Collaboration between Dev and Ops in CDS aims to:",
  "Improve flow and reduce the cost of transitions",
  "Increase silos",
  "Slow delivery",
  "Avoid ownership",0,
  "Dev/Ops collaboration improves flow."),
 ("C","A CSI (continual improvement) approach uses:",
  "The improvement model to identify and realize enhancements",
  "Fixed budgets only",
  "No measurement",
  "Blame",0,
  "Improvement model drives CDS gains."),
 ("C","Knowledge management in CDS protects against:",
  "Loss of critical information when staff leave",
  "Tooling cost",
  "Network speed",
  "Licensing",0,
  "KM retains organizational knowledge."),

 # ===== S: Drive Stakeholder Engagement (15) =====
 ("S","The purpose of Drive Stakeholder Engagement is to:",
  "Foster relationships and integrate stakeholders into value co-creation",
  "Avoid stakeholders",
  "Reduce communication",
  "Fix prices",0,
  "DSE = engage stakeholders for value."),
 ("S","A service relationship is built on:",
  "Mutual value co-creation between provider and consumer",
  "One-way delivery",
  "Payment only",
  "Contracts alone",0,
  "Relationships co-create value."),
 ("S","An interested party (stakeholder) is:",
  "Any person or org that can affect or be affected by the service",
  "Only the customer",
  "Only the supplier",
  "Only regulators",0,
  "Stakeholders have interest/affected."),
 ("S","The service consumer roles include:",
  "Customer, user and sponsor",
  "Only developer",
  "Only architect",
  "Only auditor",0,
  "Consumer = customer/user/sponsor."),
 ("S","Communication in ITIL 4 should be:",
  "Two-way, targeted and supportive of relationships",
  "One-way memos",
  "Secret",
  "Avoided",0,
  "Two-way communication builds trust."),
 ("S","The 'moments of truth' concept describes:",
  "Key interactions where stakeholder perception of value is shaped",
  "Incident timing",
  "Billing dates",
  "Project milestones",0,
  "Moments of truth shape perception."),
 ("S","A customer experience (CX) journey maps:",
  "The end-to-end experience a customer has with the service",
  "Only the contract",
  "Only the invoice",
  "Only the SLA",0,
  "CX journey = holistic experience."),
 ("S","The value of an employee experience (EX) focus is:",
  "Engaged staff deliver better service and retention",
  "Lower pay",
  "More meetings",
  "Less training",0,
  "EX drives better outcomes."),
 ("S","To manage multiple stakeholders, you should:",
  "Understand their needs, influence and desired outcomes",
  "Ignore conflicts",
  "Treat all identically",
  "Communicate once",0,
  "Tailor to each stakeholder."),
 ("S","A service mindset means:",
  "Seeing the work as delivering value to others, not just tasks",
  "Focusing on tools",
  "Avoiding users",
  "Maximizing tickets",0,
  "Service mindset = value for others."),
 ("S","Stakeholder mapping helps by:",
  "Identifying who to engage and how based on power/interest",
  "Removing stakeholders",
  "Fixing SLAs",
  "Setting prices",0,
  "Mapping guides engagement."),
 ("S","The difference between a customer and a sponsor is:",
  "The sponsor funds the service; the customer defines requirements",
  "They are identical",
  "Sponsor is the user",
  "Customer pays only",0,
  "Sponsor funds; customer defines need."),
 ("S","Feedback mechanisms should be:",
  "Continuous and used to improve the relationship and service",
  "Annual only",
  "Ignored",
  "One-way",0,
  "Continuous feedback improves value."),
 ("S","Co-creation of value requires the consumer to:",
  "Actively contribute inputs such as requirements and risks",
  "Be passive",
  "Pay only",
  "Avoid contact",0,
  "Consumers actively contribute."),
 ("S","The 'three types of利益相关者' (stakeholders) in DSE are:",
  "Those who define, consume and are affected by the service",
  "Only managers",
  "Only users",
  "Only vendors",0,
  "Define/consume/affected stakeholders."),

 # ===== H: High-velocity IT (15) =====
 ("H","High-velocity IT (HVIT) is concerned with:",
  "Using digital technology to enable fast, resilient value creation",
  "Slow manual processes",
  "Avoiding automation",
  "Paper forms",0,
  "HVIT = digital fast value."),
 ("H","The HVIT 'technical' focus includes:",
  "Automation, CI/CD, resilient and loosely-coupled systems",
  "Manual approvals",
  "Silos",
  "Fixed hardware",0,
  "HVIT tech = automation/CI-CD."),
 ("H","A minimum viable product (MVP) in HVIT is:",
  "The smallest release that yields validated learning",
  "A finished product",
  "A bug list",
  "A contract",0,
  "MVP = smallest learning release."),
 ("H","The 'fail fast' principle encourages:",
  "Experimenting and learning from small failures quickly",
  "Avoiding all risk",
  "Blaming teams",
  "No testing",0,
  "Fail fast = learn cheaply."),
 ("H","The three ways of DevOps are about:",
  "Flow, feedback and continual learning/experimentation",
  "Cost, speed, blame",
  "Silos, secrets, fear",
  "Manual, slow, fixed",0,
  "DevOps three ways = flow/feedback/learning."),
 ("H","A loosely-coupled architecture allows:",
  "Teams to deploy and change independently with less risk",
  "Tight dependencies",
  "Single points of failure",
  "Manual releases",0,
  "Loose coupling = independent change."),
 ("H","The purpose of automation in HVIT is to:",
  "Reduce toil, increase speed and improve consistency",
  "Increase manual work",
  "Add risk",
  "Slow delivery",0,
  "Automation reduces toil."),
 ("H","A value stream in HVIT should be:",
  "Optimized end-to-end for fast, safe delivery of value",
  "Maximized for handoffs",
  "Hidden",
  "Slow by design",0,
  "HVIT optimizes the stream."),
 ("H","The 'sensing' capability in HVIT means:",
  "Detecting changes and opportunities in the environment quickly",
  "Ignoring markets",
  "Fixed plans",
  "No data",0,
  "Sensing = detect change fast."),
 ("H","An anti-fragile system:",
  "Improves and grows stronger under stress and volatility",
  "Breaks under load",
  "Is static",
  "Avoids change",0,
  "Anti-fragile = strengthens under stress."),
 ("H","The HVIT guiding principle 'design for failure' means:",
  "Assume components fail and build in resilience/recovery",
  "Expect perfection",
  "Avoid redundancy",
  "Single points",0,
  "Design for failure = build resilience."),
 ("H","Continuous delivery enables:",
  "Releasing small, frequent, low-risk changes to production",
  "Big annual releases",
  "Manual deploys",
  "No testing",0,
  "CD = small frequent safe releases."),
 ("H","The 'learning organization' concept implies:",
  "Teams continually experiment, reflect and embed improvements",
  "No retrospectives",
  "Fixed knowledge",
  "Avoid feedback",0,
  "Learning org = continuous improvement."),
 ("H","The purpose of chaos engineering is to:",
  "Intentionally induce failures to test and improve resilience",
  "Avoid testing",
  "Increase outages",
  "Hide defects",0,
  "Chaos engineering = proactive resilience testing."),
 ("H","A digital product mindset shifts focus from:",
  "Delivering projects to delivering ongoing product value",
  "Value to tasks",
  "Users to tools",
  "Speed to cost",0,
  "Product over project mindset."),

 # ===== P: Direct, Plan & Improve (15) =====
 ("P","The purpose of Direct, Plan & Improve (DPI) is to:",
  "Provide a unified direction and ability to improve at all levels",
  "Only manage incidents",
  "Only approve budgets",
  "Only hire staff",0,
  "DPI = direction + improvement."),
 ("P","A strategy in ITIL 4 should be:",
  "Aligned to the organization's purpose and value streams",
  "Unrelated to goals",
  "Fixed forever",
  "Secret",0,
  "Strategy aligns to purpose."),
 ("P","The difference between vision and mission is:",
  "Vision is the aspiration; mission is the reason for existence",
  "They are identical",
  "Mission is the future",
  "Vision is daily work",0,
  "Vision = aspiration; mission = purpose."),
 ("P","A guiding principle in ITIL 4 is:",
  "A recommendation that can guide behavior across all activities",
  "A rigid rule",
  "A financial control",
  "A job title",0,
  "Guiding principles guide behavior."),
 ("P","'Focus on value' means:",
  "All activity should contribute to value for the stakeholder",
  "Ignore users",
  "Maximize cost",
  "Avoid outcomes",0,
  "Everything should create value."),
 ("P","'Start where you are' advises you to:",
  "Assess the current state before making changes, not assume",
  "Ignore the present",
  "Rebuild from zero blindly",
  "Copy others",0,
  "Start where you are = assess first."),
 ("P","'Progress iteratively with feedback' means:",
  "Deliver in manageable steps and adjust using feedback",
  "One big bang",
  "No feedback",
  "Fixed scope",0,
  "Iterate with feedback."),
 ("P","'Collaborate and promote visibility' means:",
  "Work together and make work transparent",
  "Hide work",
  "Work in silos",
  "Avoid sharing",0,
  "Collaborate; make work visible."),
 ("P","'Think and work holistically' means:",
  "Consider the whole system and its interdependencies",
  "Optimize one part only",
  "Ignore context",
  "Work in isolation",0,
  "Holistic = whole-system view."),
 ("P","'Keep it simple and practical' means:",
  "Use the minimum that works and avoid unnecessary complexity",
  "Add complexity",
  "Document everything",
  "Avoid outcomes",0,
  "Simple and practical wins."),
 ("P","'Optimize and automate' means:",
  "Improve the process before automating it",
  "Automate first, fix later",
  "Never automate",
  "Avoid improvement",0,
  "Optimize then automate."),
 ("P","A policy in ITIL is:",
  "A documented organizational intent or direction",
  "A piece of code",
  "A server",
  "An incident",0,
  "Policy = intent/direction."),
 ("P","The 'value chain' in ITIL 4 has how many activities?",
  "Six: plan, improve, engage, design/build, deliver/support, obtain/build",
  "Three",
  "Two",
  "Ten",0,
  "Six value chain activities."),
 ("P","Continual improvement should be:",
  "Embedded into every activity, not a separate phase",
  "Done once",
  "Avoided",
  "Outsourced only",0,
  "Improvement is everywhere."),
 ("P","The measurement of outcomes uses:",
  "Critical success factors and key performance indicators",
  "Opinions only",
  "No metrics",
  "Budgets only",0,
  "CSF and KPI measure outcomes."),
]

# wire in the length balancer (kills the 'pick the longest answer' cheat)
Q_raw = balance(Q_raw)

# safety net: proportional trim/pad to exactly 60
TARGET = {"C":15,"S":15,"H":15,"P":15}
assert sum(TARGET.values()) == 60, "TARGET must sum to 60"
print("raw count:", len(Q_raw), "domains:", dict(Counter(q[0] for q in Q_raw)))
while len(Q_raw) > 60:
    over = {}
    for d,t in TARGET.items():
        c = sum(1 for q in Q_raw if q[0]==d)
        if c > t: over[d] = c - t
    if not over:
        over = {d: sum(1 for q in Q_raw if q[0]==d) for d in TARGET}
    d = max(over, key=over.get)
    for i in range(len(Q_raw)-1, -1, -1):
        if Q_raw[i][0] == d:
            del Q_raw[i]; break
_pad = {
 "C":("The four dimensions of service management are:","Org/people, info/tech, partners/suppliers, value streams/processes","Only finance","Only HR","Only tools",0,"Four dimensions frame all work."),
 "S":("An SLA is:","A documented agreement on service levels between provider and consumer","A server","A ticket","A password",0,"SLA sets expected levels."),
 "H":("The 'cloud-native' approach emphasizes:","Elastic, scalable services built for the cloud","Fixed hardware","Manual ops","Paper process",0,"Cloud-native = elastic services."),
 "P":("A risk in ITIL is:","The effect of uncertainty on objectives","A known error","A change","A server",0,"Risk = uncertainty effect."),
}
while len(Q_raw) < 60:
    added = False
    for d in TARGET:
        if len(Q_raw) >= 60: break
        c = sum(1 for q in Q_raw if q[0]==d)
        if c < TARGET[d]:
            Q_raw.append(_pad[d]); added = True
    if not added: break  # defensive: never infinite-loop

# balance correct positions A/B/C/D
random.seed(2024)
targets = [0,1,2,3] * (60//4)
while len(targets) < 60:
    targets.append(len(targets) % 4)
random.shuffle(targets)
Q = []
for i,(dom,q,o0,o1,o2,o3,ai,exp) in enumerate(Q_raw):
    opts=[o0,o1,o2,o3]
    t = targets[i]
    shift = (ai - t) % len(opts)
    rotd = opts[shift:] + opts[:shift]
    Q.append({"d":dom,"q":q,"o":rotd,"a":t,"x":exp})
dist = [0,0,0,0]
for q in Q: dist[q["a"]] += 1
for i,(dom,q,o0,o1,o2,o3,ai,exp) in enumerate(Q_raw):
    assert Q[i]["o"][Q[i]["a"]] == [o0,o1,o2,o3][ai], "integrity fail at %d" % i
print("final:", len(Q), "domains:", dict(Counter(q["d"] for q in Q)), "dist:", dist, "INTEGRITY OK")

# ---------------- HTML builder (fixed: reveal only on click) ----------------
def jss(s): return s.replace("\\","\\\\").replace('"','\\"').replace("\n","\\n")
STUDYGUIDE = {
  "C":["Shift left; value streams; service desk as SPOC.","Incidents vs problems vs known errors.","Collaborate Dev/Ops; manage tech debt."],
  "S":["Stakeholders co-create value.","Customer funds, user consumes, sponsor pays.","Two-way communication; moments of truth."],
  "H":["HVIT = digital fast value.","DevOps three ways: flow/feedback/learning.","Automate, design for failure, MVP."],
  "P":["DPI = direction + improvement.","Seven guiding principles.","Six value chain activities; CSF/KPI."]
}
Q_json = "[" + ",".join(
    '{"d":"%s","q":"%s","o":["%s","%s","%s","%s"],"a":%d,"x":"%s"}' % (
        q["d"], jss(q["q"]), jss(q["o"][0]), jss(q["o"][1]), jss(q["o"][2]), jss(q["o"][3]), q["a"], jss(q["x"])
    ) for q in Q
) + "]"
DOM_json = "{" + ",".join('"%s":"%s"' % (k, jss(v)) for k,v in DOMAINS.items()) + "}"
SG_json = "{" + ",".join('"%s":["%s"]' % (k, '","'.join(jss(s) for s in v)) for k,v in STUDYGUIDE.items()) + "}"

html = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>ITIL 4 Managing Professional (MP) Practice Exam</title>
<style>
:root{--bg:#0b1020;--card:#151c2e;--fg:#e8ecf5;--muted:#9aa6c0;--accent:#6ea8fe;--good:#3ecf8e;--bad:#ff6b6b;--line:#26304a}
*{box-sizing:border-box}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;background:var(--bg);color:var(--fg);line-height:1.5}
header{padding:18px 22px;border-bottom:1px solid var(--line);display:flex;flex-wrap:wrap;align-items:center;gap:12px}
header h1{font-size:1.15rem;margin:0;font-weight:650}
.pill{background:#1d2742;border:1px solid var(--line);color:var(--muted);padding:3px 10px;border-radius:999px;font-size:.78rem}
.spacer{flex:1}
button{cursor:pointer;border:1px solid var(--line);background:#1b2540;color:var(--fg);padding:9px 16px;border-radius:8px;font-size:.92rem;transition:.15s}
button:hover{border-color:var(--accent)}
button.primary{background:var(--accent);color:#08101f;border-color:var(--accent);font-weight:600}
button:disabled{opacity:.45;cursor:not-allowed}
.toolbar{display:flex;flex-wrap:wrap;gap:10px;align-items:center;padding:14px 22px;border-bottom:1px solid var(--line)}
.modebtns button.active{background:var(--accent);color:#08101f;border-color:var(--accent)}
#timer{font-variant-numeric:tabular-nums;color:var(--muted);font-size:.9rem}
main{padding:22px;max-width:820px;margin:0 auto}
#quiz{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:22px}
.qhead{display:flex;justify-content:space-between;align-items:center;margin-bottom:14px;gap:10px}
.qdomain{font-size:.74rem;color:var(--accent);text-transform:uppercase;letter-spacing:.04em}
.qno{font-size:.8rem;color:var(--muted)}
.question{font-size:1.05rem;margin-bottom:18px;font-weight:550}
.options{display:flex;flex-direction:column;gap:10px}
.opt{display:flex;align-items:center;gap:12px;padding:12px 14px;border:1px solid var(--line);border-radius:9px;background:#121a2e;transition:.12s}
.opt:hover{border-color:var(--accent)}
.opt input{accent-color:var(--accent);width:17px;height:17px}
.opt.correct{border-color:var(--good);background:rgba(62,207,142,.12)}
.opt.wrong{border-color:var(--bad);background:rgba(255,107,107,.12)}
.opt.dim{opacity:.55}
.exp{margin-top:16px;padding:13px 15px;border-left:3px solid var(--accent);background:#101a30;border-radius:6px;font-size:.92rem;color:#cdd6ea}
.qnav{display:flex;justify-content:space-between;align-items:center;margin-top:20px;gap:10px}
.qnav .qcontrols{display:flex;gap:10px}
.score{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:24px;margin-top:22px;display:none}
.score h2{margin-top:0}
.big{font-size:2.4rem;font-weight:700;margin:6px 0}
.legend{font-size:.85rem;color:var(--muted);margin-top:8px}
#pie{display:flex;flex-direction:column;align-items:center;margin:16px 0}
#pie svg{max-width:240px}
.pielabel{font-size:.8rem;color:var(--muted);text-align:center;margin-top:4px}
.break{display:flex;flex-direction:column;gap:9px;margin-top:16px}
.brow{display:flex;justify-content:space-between;gap:12px;font-size:.9rem;padding:9px 12px;background:#121a2e;border:1px solid var(--line);border-radius:8px}
.brow .pct{font-weight:650}
.rec{margin-top:18px;padding:16px;border:1px solid var(--good);border-radius:10px;background:rgba(62,207,142,.08);display:none}
.rec h3{margin:0 0 8px;font-size:1rem}
.rec ul{margin:6px 0 0;padding-left:20px;font-size:.9rem;color:#cdd6ea}
#review{margin-top:20px}
.review-item{padding:13px 15px;border:1px solid var(--line);border-radius:9px;margin-bottom:10px;background:#121a2e}
.review-item .rq{font-weight:550;margin-bottom:6px}
.review-item .rr{font-size:.85rem}
.review-item .ok{color:var(--good)}
.review-item .no{color:var(--bad)}
.review-item .rx{font-size:.84rem;color:#cdd6ea;margin-top:6px}
footer{padding:18px 22px;color:var(--muted);font-size:.78rem;border-top:1px solid var(--line);margin-top:30px}
a{color:var(--accent)}
</style></head>
<body>
<header>
  <h1>ITIL 4 Managing Professional (MP) Practice Exam</h1>
  <span class="pill">ITIL 4</span>
  <span class="pill">60 questions</span>
  <span class="spacer"></span>
  <span id="progress" class="pill">Answered 0 / 60</span>
</header>

<div class="toolbar">
  <div class="modebtns">
    <button id="btnStudy" class="active" onclick="setMode('study')">Study mode</button>
    <button id="btnExam" onclick="setMode('exam')">Exam mode</button>
  </div>
  <span id="timer"></span>
  <span class="spacer"></span>
  <button id="endBtn" class="primary" onclick="endExam()">End exam</button>
  <button onclick="resetExam()">Reset</button>
</div>

<main>
  <div id="quiz"></div>
  <div class="score" id="score">
    <h2>Result</h2>
    <div class="big"><span id="scnum">0</span><span style="font-size:1rem;color:var(--muted)"> / 60</span></div>
    <div id="verdict" class="legend"></div>
    <div id="pie"></div>
    <div class="break" id="breakdown"></div>
    <div class="rec" id="rec"><h3>Focus area - weakest module</h3><ul id="recul"></ul></div>
    <div id="review"></div>
  </div>
</main>

<footer>
  Self-made study companion for the ITIL 4 Managing Professional (MP) designation, covering the four core modules: Create, Deliver &amp; Support (CDS), Drive Stakeholder Engagement (DSE), High-velocity IT (HVIT) and Direct, Plan &amp; Improve (DPI). Not an official AXELOS/PeopleCert product.
  Pair with the official <a href="https://www.axelos.com/certifications/itil-service-management/itil-managing-professional" target="_blank">ITIL 4 MP</a> guidance.
</footer>

<script>
const DOMAINS = __DOM__;
const STUDYGUIDE = __SG__;
const Q = __Q__;
const EXAM_MINUTES = 120;
const PASS_PCT = 70;

let mode = 'study';
let current = 0;
const answers = new Array(Q.length).fill(null);
const revealed = new Array(Q.length).fill(false);
let timer = null, remaining = EXAM_MINUTES*60;
const quiz = document.getElementById('quiz');

function setMode(m){
  mode = m;
  document.getElementById('btnStudy').classList.toggle('active', m==='study');
  document.getElementById('btnExam').classList.toggle('active', m==='exam');
  document.getElementById('timer').style.visibility = (m==='exam') ? 'visible':'hidden';
  if(m==='exam'){ startTimer(); } else { stopTimer(); document.getElementById('timer').textContent=''; }
  renderCurrent();
}
function startTimer(){
  stopTimer();
  remaining = EXAM_MINUTES*60;
  updateTimer();
  timer = setInterval(()=>{ remaining--; updateTimer(); if(remaining<=0){ stopTimer(); endExam(); } },1000);
}
function stopTimer(){ if(timer){ clearInterval(timer); timer=null; } }
function updateTimer(){
  const m=Math.floor(remaining/60), s=remaining%60;
  document.getElementById('timer').textContent='Time '+m+':'+(s<10?'0':'')+s;
}
function updateProgress(){
  const n=answers.filter(a=>a!==null).length;
  document.getElementById('progress').textContent='Answered '+n+' / '+Q.length;
}
function renderCurrent(){
  const q=Q[current];
  let hs='<div class="qhead"><span class="qdomain">'+DOMAINS[q.d]+'</span><span class="qno">Question '+(current+1)+' of '+Q.length+'</span></div>';
  hs+='<div class="question">'+q.q+'</div><div class="options">';
  const chosen=answers[current];
  const show=revealed[current];
  q.o.forEach((opt,i)=>{
    let cls='opt';
    if(show){
      if(i===q.a) cls+=' correct';
      else if(chosen===i) cls+=' wrong';
      else cls+=' dim';
    }
    hs+='<label class="'+cls+'"><input type="radio" name="opt" value="'+i+'" '+(chosen===i?'checked':'')+' onchange="choose('+i+')"> '+opt+'</label>';
  });
  hs+='</div>';
  if(show){ hs+='<div class="exp"><strong>Explanation:</strong> '+q.x+'</div>'; }
  const last = current===Q.length-1;
  hs+='<div class="qnav"><button onclick="go(-1)" '+(current===0?'disabled':'')+'>&larr; Back</button>';
  hs+='<div class="qcontrols">';
  if(mode==='study' && !revealed[current]) hs+='<button onclick="reveal()">Reveal answer</button>';
  hs+='<button class="primary" onclick="go(1)">'+(last?'Review / End':'Next &rarr;')+'</button>';
  hs+='</div></div>';
  quiz.innerHTML=hs;
}
function choose(i){ answers[current]=i; updateProgress(); renderCurrent(); }
function reveal(){ revealed[current]=true; renderCurrent(); }
function go(dir){
  const nxt=current+dir;
  if(nxt<0) return;
  if(nxt>=Q.length){ endExam(); return; }
  current=nxt; renderCurrent();
}
function endExam(){
  stopTimer();
  const answered=answers.filter(a=>a!==null).length;
  let correct=0; const dom={};
  Object.keys(DOMAINS).forEach(k=>dom[k]={t:0,c:0});
  Q.forEach((q,i)=>{ dom[q.d].t++; if(answers[i]===q.a){ correct++; dom[q.d].c++; } });
  const pct=Math.round(correct/Q.length*100);
  document.getElementById('scnum').textContent=correct;
  const pass = pct>=PASS_PCT;
  document.getElementById('verdict').textContent = 'You answered '+answered+' of '+Q.length+'. Score: '+pct+'% (ITIL 4 pass is typically 70%). '+(pass?'PASS.':'Below pass mark.')+'';
  renderPie(dom,pct);
  const bd=document.getElementById('breakdown'); bd.innerHTML='';
  Object.keys(DOMAINS).forEach(k=>{
    const d=dom[k]; const p=d.t?Math.round(d.c/d.t*100):0;
    const cls = p>=PASS_PCT?'ok':'no';
    bd.innerHTML+='<div class="brow"><span>'+DOMAINS[k]+' <span style="color:var(--muted)">('+d.t+' Q)</span></span><span class="pct '+cls+'">'+d.c+'/'+d.t+' * '+p+'%</span></div>';
  });
  const rec=document.getElementById('rec'); rec.classList.add('show');
  const weakest=Object.keys(DOMAINS).map(k=>({k,p:dom[k].t?dom[k].c/dom[k].t:1})).sort((a,b)=>a.p-b.p)[0];
  const ul=document.getElementById('recul'); ul.innerHTML='';
  (STUDYGUIDE[weakest.k]||[]).forEach(t=>ul.innerHTML+='<li>'+t+'</li>');
  const rv=document.getElementById('review'); rv.innerHTML='<h3 style="margin:18px 0 8px">Review</h3>';
  Q.forEach((q,i)=>{
    const ok=answers[i]===q.a;
    rv.innerHTML+='<div class="review-item"><div class="rq">'+(i+1)+'. '+q.q+'</div>'+
      '<div class="rr '+(ok?'ok':'no')+'">'+(ok?'Correct':'Your answer: '+(answers[i]!==null?q.o[answers[i]]:'--'))+' | Correct: '+q.o[q.a]+'</div>'+
      '<div class="rx"><strong>Why:</strong> '+q.x+'</div></div>';
  });
  document.getElementById('score').style.display='block';
  document.getElementById('score').scrollIntoView({behavior:'smooth'});
}
function renderPie(dom, pct){
  const colors={C:'#6ea8fe',S:'#3ecf8e',H:'#f5a623',P:'#c779e8'};
  const segs=Object.keys(DOMAINS);
  const total=segs.reduce((s,k)=>s+dom[k].t,0);
  const R=70,Cx=90,Cy=90,sw=26;
  let off=0,paths='';
  segs.forEach(k=>{
    const frac=dom[k].t/total, len=frac*2*Math.PI*R, col=colors[k]||'#888';
    paths+='<circle cx="'+Cx+'" cy="'+Cy+'" r="'+R+'" fill="none" stroke="'+col+'" stroke-width="'+sw+'" '+
      'stroke-dasharray="'+len+' '+(2*Math.PI*R-len)+'" stroke-dashoffset="'+(-off)+'" transform="rotate(-90 '+Cx+' '+Cy+')"></circle>';
    off+=len;
  });
  document.getElementById('pie').innerHTML=
    '<svg viewBox="0 0 180 180" width="200" height="200">'+paths+
    '<text x="90" y="84" text-anchor="middle" font-size="26" font-weight="700" fill="#e8ecf5">'+pct+'%</text>'+
    '<text x="90" y="104" text-anchor="middle" font-size="11" fill="#9aa6c0">correct</text></svg>'+
    '<div class="pielabel">Segments sized by question count per module</div>';
}
function resetExam(){
  for(let i=0;i<Q.length;i++){answers[i]=null; revealed[i]=false;}
  current=0; document.getElementById('score').style.display='none';
  if(mode==='exam') startTimer(); updateProgress(); renderCurrent();
}
setMode('study');
updateProgress();
</script>
</body></html>
"""
html = html.replace("__DOM__", DOM_json).replace("__SG__", SG_json).replace("__Q__", Q_json)
open("/Users/warrenduncan/itil4-mp-practice-exam/index.html","w").write(html)
print("written", len(html), "bytes")
