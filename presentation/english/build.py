"""Build the English edition using the shared course-template drawing helpers."""
from pathlib import Path

# Keep the generator independent of the removed Chinese presentation scripts.
base = Path(__file__).resolve().with_name('presentation_helpers.py')
exec(compile(base.read_text(), str(base), 'exec'), globals())
OUT.mkdir(parents=True, exist_ok=True)
scripts = {}

def slide(section, title, seconds, notes, refs='', cover=False, script=''):
    s = prs.slides.add_slide(original[2].slide_layout)
    for sh in list(s.shapes):
        s.shapes._spTree.remove(sh._element)
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = c('white')
    ids = {8,9,10,16} if cover else {29,30,36}
    for sh in original[0 if cover else 2].shapes:
        if sh.shape_id in ids:
            template_shape(s, sh)
    n = len(manifest) + 1
    if not cover:
        tx(s,.30,.16,10.5,.43,section,20,'white',True)
        tx(s,.65,1.05,12.0,.67,title,28,'text',True)
        tx(s,.65,6.83,11.8,.26,refs,10,'muted')
        tx(s,.65,7.28,10,.17,'AIAA 3800 · Human-Centered Artificial Intelligence',8,'text')
        tx(s,11.73,7.26,.98,.22,str(n)+('/13' if n<=13 else ' · Backup'),8,'text',align=PP_ALIGN.RIGHT)
    s.notes_slide.notes_text_frame.text = (
        f'Target duration: {seconds} seconds.\n\nSPEAKING SCRIPT\n{script}'
        f'\n\nPRESENTER NOTES\n{notes}\n\nEVIDENCE\n{refs}')
    manifest.append({'page':n,'section':section,'title':title,'seconds':seconds,'notes':notes,'script':script})
    return s

def demo(title,key,subtitle,steps,notes,script):
    s=slide('Methodology · Demo',title,35,notes,
            'Video placeholder · Insert the team’s recorded clip; no video is embedded.',script=script)
    x,y,w,h=.65,2.03,8.22,4.62375
    sh=box(s,x,y,w,h,'pale','rule');sh.name='DEMO_'+key+'_VIDEO_AREA'
    tx(s,x+.35,y+.30,w-.7,.62,subtitle,22,'text',True)
    tri=s.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE,Inches(4.42),Inches(3.67),Inches(.65),Inches(.68))
    tri.rotation=90;tri.fill.solid();tri.fill.fore_color.rgb=c('red');tri.line.fill.background()
    tx(s,x+.35,y+3.9,w-.7,.4,'Insert recorded video here',18,'muted',align=PP_ALIGN.CENTER)
    tx(s,9.3,2.15,3.4,.45,'What to observe',22,'red',True)
    for i,(a,b) in enumerate(steps):
        tx(s,9.3,2.98+i*1.1,3.2,.4,a,20,'text',True)
        tx(s,9.3,3.43+i*1.1,3.25,.65,b,17,'muted')
    return s

s=slide('','Assistive Smart Glasses',10,
        'Speaker A: introduce yourself by name at your first speaking turn. Replace member names before presenting.',
        cover=True,script='Hello, I am [name]. We built assistive smart glasses that combine scene questions, local obstacle cues and map navigation.')
tx(s,.7,1.01,11.94,.5,'HAI Course Project Presentation',22,'white',True,PP_ALIGN.CENTER)
tx(s,.7,1.62,11.94,.49,'Assistive Smart Glasses',27,'white',True,PP_ALIGN.CENTER)
tx(s,1.0,2.95,11.33,.85,'Voice-led scene understanding,\nlocal alerts and map navigation',27,'text',True,PP_ALIGN.CENTER)
tx(s,1.0,4.16,11.33,.48,'Team members: [insert names]',19,'muted',align=PP_ALIGN.CENTER)
tx(s,1.0,4.69,11.33,.42,'29 November 2026 · AIAA 3800',16,'muted',align=PP_ALIGN.CENTER)

s=slide('Motivation','From visual information to practical assistance',30,
        'Needs are based on the course project scope; no formal interviews with blind users have been conducted. Link the three tasks to the three demos.',
        script='Our course prototype addresses three everyday tasks: asking about the scene, noticing nearby obstacles, and choosing a destination. We combine these through one voice-led interface to reduce screen interaction. The user still controls destination selection and route departure. These needs come from the project scope; we have not yet validated them through a formal study with blind users.')
for x,a,b in [(.65,'Scene questions','“What is ahead?”\n“What color is the cup?”\n\nBrief spoken descriptions'),
              (4.76,'Obstacle cues','Beep rates reflect distance.\n\nFaults and missing echoes\nremain distinct states.'),
              (8.87,'Destination guidance','Speak a place name.\nHear and select a match.\nConfirm before departure.')]:
    panel(s,x,2.16,3.81,3.47,a,b)
statement(s,'Goal: reduce interaction effort while keeping key navigation choices under user control.')

s=slide('Related Work','Design influences from wearable and audio systems',25,
        'Discuss design influences, not reproduced performance. These projects are references, not evidence for this prototype’s accuracy.',
        '[1] Omi   [2] OpenSQZ Glass   [3] Microsoft Soundscape',
        script='Three open-source projects informed our design. Omi illustrates collaboration between a wearable and a phone. OpenSQZ Glass suggests separating sensing from model computation. Soundscape highlights audio interaction with the environment. We adapt these ideas to our own hardware and task flow; we do not inherit their performance claims or present their results as ours.')
xs=[.83,3.9,8.1]
for x,t in zip(xs,['Reference','Design idea','Our adaptation']):tx(s,x,2.1,4,.4,t,18,'red',True)
rows=[('Omi','Wearable–phone collaboration','Phone receives and mediates'),
      ('OpenSQZ Glass','Separate sensing and inference','Glasses capture; PC processes'),
      ('Soundscape','Audio-based interaction','Short cues; less screen use')]
for i,row in enumerate(rows):
    y=2.87+i*.88
    for x,t,w in zip(xs,row,[2.8,3.9,4.3]):tx(s,x,y,w,.65,t,18)
    line(s,.8,y+.7,12.6,y+.7)
statement(s,'Our prototype brings visual questions, map tools and local range cues into one interface.')

s=slide('Methodology','A distributed system with clear responsibilities',45,
        'Speaker B: first introduce yourself by name. Glasses use the phone hotspot. The phone also needs a reachable path to the PC; simultaneous connectivity depends on the handset and network. Telemetry remains local.',
        '[4] Hardware README / PROTOCOL   [5] Current local software working tree',
        script='I am [name], and I will explain the system. The glasses capture images and sensor data. The Android phone receives them over its hotspot, handles recording, location and playback, and generates local distance beeps. A reachable computer runs speech recognition, session orchestration and speech synthesis. Online services provide Qwen vision and chat, plus Amap place search and routes. Images are sent as snapshots for questions. Telemetry currently stays on the phone. Remote questions require a usable phone-to-computer connection; campus network isolation can interrupt that path.')
for x,w,a,b in [(.65,2.45,'ESP32 glasses','Camera / mic\nSonar / IMU\nBattery powered'),
                 (3.97,2.5,'Android phone','Voice / location\nTelemetry / beeps\nImage snapshots'),
                 (7.3,2.35,'Computer','SenseVoice ASR\nAgent / Matcha\nFastAPI backend'),
                 (10.43,2.25,'Cloud APIs','Qwen vision\nand chat\nAmap routes')]:
    node(s,x,2.15,w,2.8,a,b)
for x,t in [(3.22,'Hotspot'),(6.59,'Network'),(9.77,'API')]:
    arrow(s,x,3.31,.54,.28);tx(s,x-.12,2.76,.85,.4,t,11,'blue',align=PP_ALIGN.CENTER)
box(s,3.98,5.25,8.7,.62,'rose')
tx(s,4.19,5.38,8.28,.35,'Local distance alerts do not depend on remote model calls.',18,'red')
statement(s,'Remote Q&A requires a reachable PC; campus network isolation may block the connection.',6.25)

s=slide('Methodology','Hardware interfaces connect sensing to software',40,
        'The hardware teammate implements acquisition and firmware. The software parses the documented fields. Board recording is available as an interface; routine assistant input uses the phone microphone. Motor motion still needs physical verification.',
        '[4] Hardware commit c737d07 · README / PROTOCOL / Config',
        script='The hardware and software connect through documented interfaces. The camera exposes an HTTP MJPEG stream. The IMU and A22 sonar use separate UARTs, and telemetry travels over the XIAO v3 TCP protocol with CRC checking. The board also supports PCM microphone recording and motor commands with acknowledgements. Our current assistant normally records through the phone. An acknowledgement is protocol evidence, not proof that the motor physically vibrated. Image size is read from each received frame rather than assumed.')
xs=[.8,4.6,8.1]
for x,t in zip(xs,['Hardware module','Board interface','Software use']):tx(s,x,2.0,3.8,.4,t,18,'red',True)
rows=[('XIAO ESP32S3 + camera','HTTP MJPEG /stream','Scene and direction Q&A'),
      ('YB-MRA02-V10 IMU','UART1 · GPIO44','Orientation and sample age'),
      ('DYP-A22 sonar','UART2 · GPIO1','Three local alert bands'),
      ('PDM microphone','16 kHz PCM16 / BOOT','Board recording and transfer'),
      ('DRV2605L + LRA','I²C · GPIO5 / GPIO6','Motor commands and ACKs')]
for i,row in enumerate(rows):
    y=2.7+i*.56
    for x,t in zip(xs,row):tx(s,x,y,3.7,.43,t,16)
    line(s,.8,y+.45,12.55,y+.45)
box(s,.8,5.71,11.75,.62,'pale')
tx(s,1,5.83,11.3,.36,'HTTP :80 for images · TCP :9000 for telemetry, PCM and commands · XIAO v3 + CRC32',16)

s=slide('Methodology','The Agent coordinates tools and session state',45,
        'The Agent uses local intent rules and bounded session state, not unrestricted LLM tool use. Up to eight visual target names and six chat rounds are retained. Confirm changes of destination and departure.',
        '[5] app/assistant.py · assistant_intents.py · chat.py',
        script='Here, Agent means intent routing plus session state, rather than a model freely controlling every tool. Voice transcription or text enters the same interface. Rules select vision, maps, device status or chat, while session state retains candidate places, a route, recent target names and recent chat. For example, after asking about a cup’s color, “Where is it?” can reuse the target name and invoke vision again. This is contextual reference resolution, not continuous object tracking. Timeouts and readable errors help preserve the interaction when a service fails.')
node(s,.65,2.14,2.4,1.8,'Voice / text','SenseVoice ASR\nor direct text')
arrow(s,3.22,2.92,.42,.24)
node(s,3.82,2.14,4.2,1.8,'Intent + session state','Rule routing, places and routes\nVisual targets and recent chat')
arrow(s,8.22,2.92,.42,.24)
node(s,8.83,2.14,3.85,1.8,'Tools','Vision / maps / range\nDevice status / chat')
pairs=[('“What color is the cup?”','Vision answers using the submitted image.'),
       ('“Where is it?”','Resolve “it” to cup; invoke vision again.'),
       ('“Go to the library.”','Search → select a place → confirm departure.')]
for i,(a,b) in enumerate(pairs):
    y=4.45+i*.48
    tx(s,.85,y,4,.4,a,18,'red',True);tx(s,5.12,y,7.15,.4,b,18)
statement(s,'Navigation and visual context share a session; model calls have timeouts and error feedback.',6.3)

demo('Demo A · Visual Q&A and a follow-up question','A','Color and relative-direction questions',
     [('Ask','Point at a cup; ask its color.'),('Follow up','Ask: “Where is it?”'),('Verify','Inspect the submitted image.')],
     'Speaker C: introduce yourself by name. Play about 25 seconds, then explain for ten seconds. Use only claims actually demonstrated in the recording. No clip is embedded yet.',
     'I am [name]. This clip shows a scene question followed by a reference to the same target. Check the displayed input image alongside the answer.')

s=slide('Methodology','Three distance bands trigger local phone beeps',35,
        'Thresholds are configurable engineering choices, not validated safety distances. Beyond 80 cm, silence does not mean the path is safe. The app must remain in the foreground; opening independent Amap pauses telemetry.',
        '[5] TelemetryWire.java · TelemetryMonitor.java · WarningRules',
        script='Obstacle cues use deterministic rules on the phone, independent of the language model. Up to thirty centimeters produces a beep every two hundred milliseconds. Thirty to fifty uses four hundred and fifty, and fifty to eighty uses eight hundred and fifty. Invalid, missing or stale measurements remain explicit states instead of reusing an old distance. These thresholds need user evaluation. Silence beyond the alert range does not establish a safe path, and current telemetry requires the app to stay in the foreground.')
for i,(rng,period,caption) in enumerate([('≤ 30 cm','200 ms','Fast'),('>30 to 50 cm','450 ms','Medium'),('>50 to 80 cm','850 ms','Slow')]):
    x=.65+i*4.11
    box(s,x,2.15,3.81,2.50,'pale')
    tx(s,x+.24,2.4,3.33,.5,rng,24,'red',True)
    tx(s,x+.24,3.15,3.33,.6,caption,28,'text',True)
    tx(s,x+.24,3.94,3.33,.4,'One beep every '+period,17,'muted')
tx(s,.8,5.05,11.8,.75,'No echo, faults and stale samples are shown explicitly; old distances are not reused.',21,'text',True)
statement(s,'Current alerts require the app in the foreground. Physical motor response remains unverified.',6.25)

demo('Demo B · Distance bands and orientation feedback','B','Sonar beep rates and IMU readings',
     [('Distance bands','Slow → medium → fast beeps'),('Orientation','Observe updated IMU values.'),('Fault handling','Move the target or disconnect.')],
     'Play approximately 25 seconds with the original audio. Explain only what the video contains. If the recording has no IMU motion, emphasize sonar instead. Video remains a placeholder.',
     'Listen for the beep rate changing with distance. The display also exposes sensor state and orientation. These are local measurements, not a model’s safety judgement.')

s=slide('Methodology','Navigation combines map search and user choice',35,
        'Speaker D: introduce yourself by name. For three members, use the agreed allocation. Repeat the actual place name and address. Amap handles its own navigation audio. There is no automatic completion callback; the user returns manually.',
        '[5] assistant.py / maps.py   [6] Official Amap Android walking-navigation documentation',
        script='I am [name]. Navigation starts from a spoken or typed destination. The assistant searches map candidates, reads the name and address, and preserves the selection until departure is confirmed. It can use Amap route steps inside our interface or hand the endpoint to the Amap app. The map provides the route; the language model does not invent turns. Stale location stops specific guidance. After independent Amap navigation, the user must return to our app manually.')
for i,(a,b) in enumerate([('Destination','Voice or text'),('Candidates','Name and address'),('Selection','Choose the place'),('Departure','Start route / Amap')]):
    x=.65+i*3.1
    node(s,x,2.1,2.72,1.7,a,b)
    if i<3:arrow(s,x+2.81,2.84,.2,.2)
panel(s,.65,4.15,5.85,1.75,'Route inside 3800','Location → Amap steps → speech')
panel(s,6.8,4.15,5.85,1.75,'Handoff to Amap','Endpoint → Amap app → navigation audio')
statement(s,'Stale location stops turn guidance. Return from the Amap app to 3800 is currently manual.',6.3)

demo('Demo C · From a spoken place to map navigation','C','Place search, address check and departure',
     [('Search','Speak a specific place name.'),('Check','Listen to the place and address.'),('Start','Show the map or route handoff.')],
     'Play about 25 seconds and explain for ten seconds. If the clip opens Amap, identify the app handoff explicitly. Redact personal notifications, accounts and precise private locations. Video is not embedded.',
     'This clip follows destination search, address verification and departure. If Amap opens, its app takes over route guidance. Returning to our assistant remains a manual action.')

s=slide('Experimental Procedure','Separate software tests from device evidence',45,
        'The 141 Python tests were rerun on 29 November 2026 in the preceding presentation work. Java protocol checks passed. Historical hardware reception was recorded on 22 November 2026; it does not establish current connectivity. No new hardware test was performed for translation.',
        'Software test record: 2026-11-29   [5] tests/ and docs/PROJECT_WORKFLOW.md',
        script='We separate three forms of evidence. Unit and API tests check thresholds, invalid inputs, timeouts and session behavior. Protocol and simulator checks examine framing, CRC handling, reconnection and interface behavior. Historical device records show camera, sonar and IMU reception in the tested setup. The software run recorded one hundred and forty-one passing Python tests, plus Java protocol checks. These verify implementation behavior, not recognition accuracy. The next evaluation should measure question-answer correctness, median and tail latency, and how often tasks need recovery.')
xs=[.85,3.75,8.8]
for x,t in zip(xs,['Layer','Method','What it establishes']):tx(s,x,2.03,3.9,.4,t,18,'red',True)
rows=[('Unit / API','Thresholds, faults, timeouts, state','Behavior and edge cases'),
      ('Protocol / simulator','Framing, CRC, reconnect, UI','Interface and state handling'),
      ('Devices / services','Historical telemetry and API records','Feasibility in recorded cases')]
for i,row in enumerate(rows):
    y=2.78+i*.83
    for x,t,w in zip(xs,row,[2.7,4.8,3.8]):tx(s,x,y,w,.66,t,17)
    line(s,.8,y+.7,12.55,y+.7)
box(s,.85,5.61,11.7,.7,'rose')
tx(s,1.05,5.77,11.25,.4,'Next: measure Q&A correctness, end-to-end p50/p95 latency and task recovery.',18,'red')

s=slide('Key Findings','A working prototype, with evaluation still ahead',45,
        'Do not present 141 tests as an accuracy score. Historical camera/IMU/sonar reception and software evidence have different scopes. The motor, background operation and user evaluation remain open. End the main talk and begin the two-minute Q&A.',
        'Evidence: local software tests, documented protocol and historical device/service records',
        script='Our main result is an integrated demonstrable prototype: image snapshots feed visual questions and map tools, while distance and orientation produce local phone feedback. The separation lets local cues avoid waiting for cloud inference, and session state supports follow-up requests. However, the current app pauses telemetry in the background, and remote questions depend on network reachability. Physical motor response and long-term stability still need evaluation. We have no systematic recognition-accuracy or field-safety results, and no formal user study yet. Thank you; we welcome your questions.')
box(s,.65,2.05,3.2,3.65,'rose')
tx(s,.94,2.31,2.6,1.0,'141',61,'red',True)
tx(s,.94,3.49,2.65,.9,'Python tests\npassed',23,'text',True)
tx(s,.94,4.65,2.65,.7,'Additional Java protocol\nand simulator checks',16,'muted')
tx(s,4.25,2.16,7.9,.45,'Implemented flows',22,'red',True)
tx(s,4.25,2.83,8.05,1.2,'Image snapshots → Agent Q&A and map tools\nDistance / orientation → local phone feedback',22)
tx(s,4.25,4.38,7.9,.45,'Evaluation gaps',22,'red',True)
tx(s,4.25,5.0,8.05,1.1,'User studies, long-term stability, motor response and background use\nNo systematic recognition-accuracy or field-safety measurements',18,'muted')
statement(s,'Q&A · Thank you',6.45)

s=slide('Appendix','Key parameters and current limitations',0,
        'Backup only. Firmware config specifies VGA; historical received frames may differ, so inspect actual dimensions. The IMU does not replace GPS. Local telemetry is not forwarded to the desktop Agent.',
        '[4] Firmware c737d07   [5] Current local working tree')
rows=[('Images','HTTP :80 /stream; VGA configured; use actual received frame dimensions'),
      ('Telemetry','TCP :9000; 28-byte little-endian header; CRC32; one client'),
      ('Voice','Phone microphone → SenseVoice → vision / chat → Matcha'),
      ('Session','Up to 8 visual target names and 6 chat rounds; default 15 minutes'),
      ('Limitations','Telemetry stays on phone; pauses in background; IMU shows orientation')]
for i,(a,b) in enumerate(rows):
    y=2.07+i*.83;tx(s,.85,y,2.4,.5,a,21,'red',True);tx(s,3.2,y,9.0,.65,b,18)

s=slide('Appendix','Speaking roles and the eight-minute schedule',0,
        'Names and team size are unknown. Every member must speak and first introduce themselves. The four-member split follows page order; the three-member split requires rehearsed handovers. Replace role letters with actual names.')
panel(s,.7,2.1,5.8,2.88,'Four-member option','A  Slides 1–3: aim and related work\nB  Slides 4–5: architecture and hardware\nC  Slides 6–9: Agent and perception demos\nD  Slides 10–13: navigation and findings')
panel(s,6.8,2.1,5.8,2.88,'Three-member option','A  Motivation, related work and findings\nB  Architecture, hardware and sonar demo\nC  Agent, visual Q&A and navigation\nRehearse the handovers between topics.')
tx(s,.85,5.35,11.5,.88,'460 s of content + 20 s transition buffer = 8 minutes\nQ&A: 2 additional minutes · Introduce your name when first speaking.',21,'red',True)

s=slide('References','Project repositories and supporting references',0,
        'Hardware uses the fixed commit shown; software evidence includes local unpushed changes. Related projects are design references, not sources for measured results. The latest course requirement is eight minutes plus two minutes Q&A.')
refs=[('[1] Omi · Wearable–phone collaboration','O'),
      ('[2] OpenSQZ Glass · Sensing and computation','Q'),
      ('[3] Microsoft Soundscape · Audio interaction','M'),
      ('[4] XIAO_ESP32S3_Stream · c737d07','H'),
      ('[5] 3800 software and local update records','S'),
      ('[6] Amap · Android walking navigation','A')]
for i,(a,key) in enumerate(refs):
    y=2.0+i*.65
    tx(s,.85,y,5.7,.48,a,16,'text',True)
    url=SOURCES[key];shown=url.replace('https://','')
    if key=='H':shown='github.com/MoliaiELS/XIAO_ESP32S3_Stream'
    sh=tx(s,6.65,y,5.85,.48,shown,12,'blue')
    for p in sh.text_frame.paragraphs:
        for r in p.runs:r.hyperlink.address=url;r.font.color.rgb=c('blue');r.font.underline=False
tx(s,.85,6.13,11.6,.42,'Course brief: AIAA3800_Presentation_Requirements.md · 8-minute talk + 2-minute Q&A.',14,'muted')

# Remove the original example slides while retaining their template artwork and layout.
for s in original:
    for item in list(prs.slides._sldIdLst):
        if prs.part.related_slide(item.rId) is s:
            prs.part.drop_rel(item.rId);prs.slides._sldIdLst.remove(item);break
assert len(manifest)==16
assert sum(d['seconds'] for d in manifest)==460
prs.core_properties.title='AIAA 3800 · Assistive Smart Glasses'
prs.core_properties.subject='English course-template edition · 8-minute presentation'
prs.core_properties.author='AIAA 3800 Project Team'
prs.save(OUT/'AIAA3800_Assistive_Smart_Glasses.pptx')
(OUT/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
md=['# Speaker script and timing','',
    'Main talk: 460 seconds plus a 20-second transition buffer. Q&A: 120 seconds. Names and three demo videos still need to be inserted. Each demo budget includes 25 seconds of video and ten seconds of explanation.','',
    'The script is in English; the implemented assistant and recordings may still use Mandarin. Translating the slides does not change the software language.','']
elapsed=0
for d in manifest:
    if d['seconds']:
        start=elapsed;elapsed+=d['seconds'];tag=f'{start//60:02d}:{start%60:02d}–{elapsed//60:02d}:{elapsed%60:02d}'
    else:tag='Q&A backup; outside the main talk'
    md += [f'## Slide {d["page"]} · {d["title"]}','',tag,'',d['script'] or '*Use this slide only when relevant to a question.*','',
           '**Presenter notes:** '+d['notes'],'']
(OUT/'SPEAKER_NOTES.md').write_text('\n'.join(md).rstrip()+'\n')
print('English deck generated:',len(manifest),'slides;',elapsed,'seconds of main content.')
