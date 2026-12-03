from pathlib import Path
from datetime import datetime
import json, re, hashlib, zipfile
from PIL import Image
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT

ROOT=Path(__file__).resolve().parent
def read(name): return json.loads((ROOT/'logs'/name).read_text(encoding='utf-8'))
gh=read('github_evidence.json'); checks=read('command_results.json'); browser=read('browser_results.json')
pr1=gh['pr1_pr']['structuredContent']['pull_request']; pr2=gh['pr2_pr']['structuredContent']['pull_request']
doc=Document(); sec=doc.sections[0]
sec.page_width=Inches(8.27);sec.page_height=Inches(11.69)
sec.top_margin=sec.bottom_margin=Inches(.7);sec.left_margin=sec.right_margin=Inches(.75)
for name in ['Normal','Title','Subtitle','Heading 1','Heading 2','Caption']:
    st=doc.styles[name];st.font.name='Times New Roman';st.font.color.rgb=RGBColor(0,0,0)
    st._element.get_or_add_rPr().rFonts.set(qn('w:eastAsia'),'Times New Roman')
doc.styles['Normal'].font.size=Pt(12)
doc.styles['Normal'].paragraph_format.space_after=Pt(6)
doc.styles['Normal'].paragraph_format.line_spacing=1.05
doc.styles['Title'].font.size=Pt(20);doc.styles['Title'].font.bold=True
doc.styles['Subtitle'].font.size=Pt(12)
doc.styles['Heading 1'].font.size=Pt(14);doc.styles['Heading 1'].font.bold=True
doc.styles['Heading 1'].paragraph_format.space_before=Pt(12)
doc.styles['Heading 1'].paragraph_format.space_after=Pt(6)
doc.styles['Caption'].font.size=Pt(10);doc.styles['Caption'].font.italic=True;doc.styles['Caption'].font.bold=False
for st in doc.styles:
    if st.type in (1,2):
        st.font.name='Times New Roman'
        fonts=st._element.get_or_add_rPr().get_or_add_rFonts()
        for attr in list(fonts.attrib):
            if 'Theme' in attr:del fonts.attrib[attr]
        for slot in ['ascii','hAnsi','eastAsia','cs']:fonts.set(qn('w:'+slot),'Times New Roman')
        for node in st._element.xpath('.//w:pBdr | .//w:spacing[@w:val]'):
            node.getparent().remove(node)
needs_page=False
def apply_page(para):
    global needs_page
    if needs_page:
        para.paragraph_format.page_break_before=True;needs_page=False
    return para
footer=sec.footer.paragraphs[0];footer.alignment=WD_ALIGN_PARAGRAPH.CENTER
footer.add_run('Task 09 | ')
fld=OxmlElement('w:fldSimple');fld.set(qn('w:instr'),'PAGE');footer._p.append(fld)
def p(s='',bold=False):
    para=apply_page(doc.add_paragraph());run=para.add_run(s);run.bold=bold;return para
def h(n,s): apply_page(doc.add_heading(f'{n} {s}',level=1))
def page():
    global needs_page
    needs_page=True
def table(headers,rows,widths):
    t=doc.add_table(rows=1, cols=len(headers));t.alignment=WD_TABLE_ALIGNMENT.CENTER;t.autofit=False
    for c,w in zip(t.columns,widths):c.width=Inches(w)
    for i,s in enumerate(headers):t.rows[0].cells[i].text=s
    for row in rows:
        cells=t.add_row().cells
        for i,s in enumerate(row):cells[i].text=str(s)
    for j,row in enumerate(t.rows):
        for i,c in enumerate(row.cells):
            c.width=Inches(widths[i]);c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
            props=c._tc.get_or_add_tcPr();margin=OxmlElement('w:tcMar')
            for side in ['top','left','bottom','right']:
                e=OxmlElement('w:'+side);e.set(qn('w:w'),'70');e.set(qn('w:type'),'dxa');margin.append(e)
            props.append(margin)
            borders=OxmlElement('w:tcBorders')
            for side in ['top','left','bottom','right']:
                e=OxmlElement('w:'+side);e.set(qn('w:val'),'single');e.set(qn('w:sz'),'4');e.set(qn('w:color'),'D9D9D9');borders.append(e)
            props.append(borders)
            if j==0:
                shade=OxmlElement('w:shd');shade.set(qn('w:fill'),'E9EDF1');props.append(shade)
            for para in c.paragraphs:
                para.paragraph_format.space_after=Pt(3);para.paragraph_format.line_spacing=1
                if j==0:para.paragraph_format.keep_with_next=True
                for r in para.runs:r.font.size=Pt(11);r.bold=j==0
        no_split=OxmlElement('w:cantSplit');row._tr.get_or_add_trPr().append(no_split)
    repeat=OxmlElement('w:tblHeader');t.rows[0]._tr.get_or_add_trPr().append(repeat)
    p();return t

doc.add_paragraph('Task 09 Resolve and Merge Safely',style='Title')
doc.add_paragraph('Smart Campus Room Availability Checker',style='Subtitle')
p('Independent final verification report | Participant A - Repository Owner and Integration Manager')
p('Verification date: 3 December 2026 | Time zone: Asia/Qyzylorda (UTC+05:00)')
p('Decision: ALREADY MERGED - VERIFIED, with historical review evidence gaps described below.',True)
h(1,'Objective')
p('Verify the merged duration feedback implementation independently, confirm the booking acceptance criteria, and preserve reproducible evidence for Task 09. Both pull requests were merged before this verification. This report therefore records post-merge verification, rather than claiming that these new checks ran before the historical merges.')
p('The lesson PDFs provide academic context. Practice slide 26 defines Task 09 and slides 27 and 29 describe the evidence and review gate. The pasted task request governs this work. No submission, deployment, merge, approval, issue closure, commit, push, or source edit was performed.')
h(2,'Repository and Pull Request Status')
p('Repository: https://github.com/Thecool01/software-week14-group-work')
p('Baseline: 72fbcd40de93d29a4b20afc794f757a0e56a6260')
p('Verified merged commit: d9d3cc47a233f06255b669890828f88eb9fe52e6')
p('The original checkout remained on docs/agent-task at 85fed5eaab4e11863eac21881a6cf2dfd68b0af1. Its local main remains at the baseline. The pre-existing untracked tests.js was preserved. git fetch origin succeeded with the necessary filesystem access, and origin/main remained at the verified SHA on the final refresh. An archive of that commit was tested in a separate temporary directory.')
table(['Item','Observed status','Recorded evidence'],[
['PR #1','Merged 16:40:02 UTC+05','Author Mark6374; merge d9d3cc4; documentation only'],
['PR #2','Merged 16:38:37 UTC+05','Author xlebur; merge 8cd8b35; implementation and tests'],
['Issue #3','Closed as completed','Assigned to xlebur; linked by Closes #3 in PR #2'],
['Issue #4','Closed as completed','Assigned to xlebur; linked by Closes #4 in PR #2']], [1,2,3.7])
p('The combined baseline-to-final diff contains four files: docs/agent-task.md, src/lib/availability.ts, src/components/CommonContractChecker.test.tsx, and src/lib/availability.duration-feedback.test.ts. The only production change expands the duration message using MAX_BOOKING_MINUTES. The existing exact UI assertion was updated to the new exact message; no assertion was weakened. Fixture data, dependency manifests, validation decisions, rule priority, and UI design remain unchanged.')
h(3,'Review Comment Resolution')
table(['Finding','Resolution and evidence','Assessment'],[
['Incorrect closing references','PR #2 now uses Closes #3 and Closes #4. Author response and final review confirm correction.','Addressed'],
['Combined invalid interval and excessive duration','Commit 5830401 adds a test preserving INVALID_INTERVAL before DURATION_LIMIT for 15:00 + 600 minutes.','Addressed'],
['Opaque numeric test times','Commit 5830401 adds hm() using the existing time conversion helper.','Addressed'],
['Hard-coded mock explanation limit','Author agreed to a separate follow-up. Creation of that follow-up issue was not verified.','Optional follow-up']], [1.6,4,1.1])
p('Mark6374 requested changes on PR #2 at 16:19:24 and approved at 16:33:17 after reviewing 5830401. The author is xlebur, so the approval is independent. Approval preceded the 16:38:37 merge. The author replied to both inline comments and the top-level review. Two inline threads still have is_resolved=false; one is outdated. Their substantive concerns were addressed and explicitly accepted in the final approval, but the GitHub thread flags were not changed.')
p('No review submissions, review threads, or conversation comments were returned for PR #1. Its independent human approval is NOT CONFIRMED. A merge by another participant is not treated as approval evidence. PR #1 title/body retain old issue numbering; Issue #4 body still refers to Issue #1. The actual closing links in PR #2 are correct, but metadata traceability is not fully tidy.')
p('The PR #2 description still reports an old red-before result of 3 failed / 4 passed. The final reviewer records 4 failed / 4 passed after the eighth test was added. That historical red-before run was not repeated during this task, because no production source was altered for verification.')
h(4,'Pre Merge Automated Verification')
p('These commands were rerun independently after the historical merges, against the exact final commit. Expected counts came from the task request; observed counts below come from saved command output. The supplied baseline result of 121 tests in 12 files is historical user-provided evidence, not an independently repeated baseline run.')
observed=['Locked dependencies installed','129 passed in 13 files','Passed','Passed','Production bundle built','8 passed in 1 file']
expected=['Successful locked install','129 tests / 13 files','No TypeScript errors','No lint errors','Successful production build','8 focused tests']
table(['Command','Expected','Observed','Exit and seconds'],[[r['command'],expected[i],observed[i],f"{r['exit_code']} / {r['duration_seconds']:.3f}s"] for i,r in enumerate(checks)],[2.15,1.4,1.95,1.2])
p('The final runner invokes the existing npm CLI through bundled Node 24.22.3 and prepends that Node directory to PATH. No project dependency version or lockfile was changed. The complete invocation, timestamps, working directory, output, measured wall duration, and exit code are retained in logs/.')
p('Earlier attempts are preserved separately. The sandbox initially blocked npm cache access (EPERM), leaving the tool executables absent; all five downstream commands then failed to start. A later run under system Node 24.13.1 passed checks but emitted EBADENGINE for jsdom and w3c-xmlserializer. A console Unicode encoding error interrupted one evidence-printing attempt after npm test succeeded; UTF-8 output handling was corrected in the evidence runner.')
p('npm ci reported 25 dependency audit findings: 2 low, 7 moderate, 13 high, and 3 critical. These are install audit counts, not independently triaged application vulnerabilities. No audit fix or dependency upgrade was attempted. The build emitted the outdated caniuse-lite/Browserslist warning. The final lint output and any install-script notices are preserved verbatim; historical ESLint compatibility warnings are not assumed to recur.')
h(5,'Regression Test Results')
table(['Regression group','Expected and observed behavior'],[
['121 minutes','Rejected; exact new message; DURATION_LIMIT preserved (two tests).'],
['180 minutes','Rejected; plural wording says shorten it by 60 minutes.'],
['120 minutes','Available when other constraints pass; no duration error.'],
['0 minutes','INVALID_INTERVAL; no excessive duration message.'],
['Combined errors','15:00 + 600: invalid interval is primary; excessive duration remains secondary.'],
['Other booking rules','Overlap and blocked room rejected; both touching endpoints allowed.'],
['Immutability','Serialized complete rooms fixture remains unchanged after checks.']], [1.65,5.05])
p('The focused file contains eight tests. The complete suite also covers invalid or non-finite inputs, future start time, filtering, fixture integration, common-contract mapping, and UI state changes. Together with the inspected unchanged predicates, this supports project AC1 through AC5 without changing acceptance criteria.')
h(6,'Manual Verification Matrix')
p('CONFIRMED by automated browser interaction in installed Chrome '+browser['browser']+'. Desktop viewport: 1440 x 1000. Each scenario was repeated at 375 x 812 and 320 x 740. Full-page screenshots can be taller than the viewport because the page scrolls vertically. These are genuine browser captures, not reconstructed screens.')
table(['ID','Request and blocked flag','Expected','Observed'],[[x['id'],f"{x['start']} + {x['duration']} min; {'Yes' if x['blocked'] else 'No'}",x['expected'],x['observed']+'; PASS at all 3 widths'] for x in browser['scenarios']],[.45,1.65,1.7,2.9])
p('T03 displayed exactly: "Booking cannot be longer than 120 minutes. You requested 121 minutes; shorten it by 1 minute." T04 used "shorten it by 60 minutes." T08 displayed the invalid same-day interval reason, preserving priority over the 600-minute hint.')
p('A101 retained all three bookings throughout: 09:00-10:00 Faculty Meeting, 13:00-14:00 Workshop, and 17:00-18:00 Review Session. The browser compared the whole displayed booking list before and after every scenario. Automated fixture immutability tests and unchanged fixture file hashes provide additional evidence beyond the display.')
p('No horizontal overflow occurred at either mobile width. The long message and structured reason codes wrapped, inputs and booking cards remained accessible by vertical scrolling, and Tab moved from Start Time to Duration. Campus Checker capacity/equipment filters, B220 selection, and the Explain availability action worked; filters and selection survived mode switching; reloading restored Campus Checker as the default. No browser page errors were recorded. These observations support AC6; exhaustive keyboard, assistive technology, and cross-browser testing were not performed.')
h(7,'Merge Gate Assessment')
table(['Condition','Assessment','Evidence or limitation'],[
['Both issues linked','PASS for PR #2','Closes #3 / Closes #4; both closed; stale cross-references remain elsewhere.'],
['Agreed scope','PASS','Four-file diff; no fixture or dependency changes.'],
['Review responses','PASS in substance for PR #2','Author replies, changed tests, final approval; two thread flags remain open.'],
['Required checks','PASS now','All six required commands exit 0; historical timing is separate.'],
['Independent approval','PR #2 confirmed; PR #1 not confirmed','Mark6374 approved xlebur before merge; no PR #1 review evidence returned.'],
['Blocking code findings','None reproduced','All requested scenarios pass; audit findings remain untriaged.'],
['Fixture unchanged','PASS','Empty protected-file diff, content hashes and regression assertions.']], [1.55,1.8,3.35])
p('Branch protection and GitHub Actions are not required for this practice and were not used as gate failures. Manual human approval and reproducible test results form the agreed review mechanism. Optional cleanup remains: resolve answered thread flags, repair stale textual references, and correct the historical red-before count in PR #2.')
h(8,'Merge Decision')
p('ALREADY MERGED - VERIFIED',True)
p('Both PRs are already merged on GitHub and the final integrated implementation passes independent automated and browser checks. This decision confirms merged status and functional behavior. It does not certify an undocumented historical approval for PR #1. No new merge action is authorized or needed. For a complete academic review trail, a participant must supply any existing independent PR #1 review record or explicitly acknowledge that the approval was not recorded.')
h(9,'Post Merge Verification')
p('Post-merge verification was actually completed on d9d3cc47a233f06255b669890828f88eb9fe52e6. PR #2 merge commit 8cd8b359991d63b00b14c085dac00e55acee871b is an ancestor of the final PR #1 merge. All 48 archived tracked files match the final Git tree after normalizing Git archive CRLF line endings to LF. The integrity log retains raw and normalized hashes for the protected files. No application, test, fixture, package, or lockfile edits were made. Verification outputs and temporary node_modules/dist files were created separately.')
h(10,'Final Commit History')
history=[('72fbcd40de93d29a4b20afc794f757a0e56a6260','Baseline first commit'),('1675bdb252330a58200ef2a06d01b004f8444273','Improve duration feedback'),('aba2aa974624e027e5031595dc67afc644d1de56','Add initial focused regression tests'),('d32224f258ffef3eca81a1e367a73906d0114b66','Add background agent task design'),('cd79d4cc61f3bf11b286ea1653db3b929226c58a','Correct issue numbers in task document'),('85fed5eaab4e11863eac21881a6cf2dfd68b0af1','Clarify task header references'),('58304013c18529ceb7bb3f990628b01dbb59afb1','Address review and test readability'),('8cd8b359991d63b00b14c085dac00e55acee871b','Merge PR #2'),('d9d3cc47a233f06255b669890828f88eb9fe52e6','Merge PR #1 and final verified commit')]
for sha,desc in history:p(desc+': '+sha)
p('The feature and documentation commits were developed on separate branches; this list summarizes the integrated history rather than implying a single linear development sequence. The raw Git log records exact dates and graph relationships.')
h(11,'Evidence Matrix')
table(['Evidence','Files','Supports'],[
['Repository snapshot','logs/git_status_before.txt, git_branches.txt, git_remotes.txt, git_history.txt','Branch, remote and commit traceability'],
['Change review','logs/change_scope.txt, implementation_diff.txt, protected_files_diff.txt','Focused diff and unchanged fixtures/dependencies'],
['GitHub records','logs/github_evidence.json; GitHub screenshots','PR/issue status, author responses, approval and thread flags'],
['Automated results','logs/command_results.json; npm_ci.txt, npm_test.txt, typecheck.txt, lint.txt, build.txt','Actual output, timing and exit codes'],
['Focused regression','logs/focused_regression.txt','8 focused tests'],
['Browser results','logs/browser_results.json; T01-T08 desktop and mobile screenshots','Scenario matrix, messages, display immutability and responsive behavior'],
['Preservation','logs/final_integrity.json','Original checkout and protected-file content hashes'],
['Earlier attempts','logs/initial_* and system_runtime_*','Transparent failure and runtime history']], [1.4,3.65,1.65])
p('Terminal screenshots were not captured. Raw text logs are the terminal evidence; no imitation terminal images were generated. GitHub and application figures are direct browser screenshots. One initial approval capture encountered duplicate element IDs; a separate successful capture and text log preserve the approval. The original browser log retains that capture error honestly.')
h(12,'Conclusion')
p('The merged change improves corrective duration feedback while preserving rejection of excessive durations and all other booking decisions. All 129 automated tests, eight focused regressions, typecheck, lint, build, and the desktop/mobile scenario matrix passed. Review caught incorrect closing issue IDs and a missing combined-error regression before PR #2 was approved and merged.')
p('No functional merge blocker was reproduced. Remaining limitations are documentary: PR #1 approval is not confirmed, two answered inline threads remain marked unresolved, and stale references/counts remain in descriptions. The install audit findings require separate human triage. Participant A should retain these qualifications and provide missing historical evidence before presenting the entire collaboration trail as fully documented.')
page();h(13,'Screenshots and Evidence')
p('Figures are genuine captures from this verification. Mobile comparison figures display the controls and result using Word image cropping; their original full-resolution PNGs remain embedded and are also available in screenshots/. All desktop scenario captures and GitHub status captures are displayed uncropped. No screenshot content was fabricated.')
figure=0
def caption(text):
    global figure
    figure+=1
    para=doc.add_paragraph(f'Figure {figure}. {text}',style='Caption');para.paragraph_format.keep_with_next=False
def picture(filename,width=None,height=None,container=None,crop=None):
    par=container or apply_page(doc.add_paragraph());par.alignment=WD_ALIGN_PARAGRAPH.CENTER
    par.paragraph_format.space_after=Pt(2)
    file=ROOT/'screenshots'/filename
    if crop:
        w,h=Image.open(file).size;top,bottom=crop;visible=h*(1-top-bottom)
        shape=par.add_run().add_picture(str(file),width=Inches(width),height=Inches(width*visible/w))
        fill=shape._inline.graphic.graphicData.pic.blipFill
        rect=OxmlElement('a:srcRect');rect.set('t',str(round(top*100000)));rect.set('b',str(round(bottom*100000)));fill.insert(1,rect)
    else:shape=par.add_run().add_picture(str(file),width=Inches(width) if width else None,height=Inches(height) if height else None)
    shape._inline.docPr.set('descr',filename.replace('_',' '))
    return par
for i,x in enumerate(browser['scenarios']):
    if i%2==0 and i>0:page()
    picture(x['screenshot'],width=6.0)
    caption(f"{x['id']} desktop: {x['start']} + {x['duration']} minutes, blocked {'yes' if x['blocked'] else 'no'}; {x['observed']}.")
for x in browser['scenarios']:
    page();p(f"{x['id']} mobile comparison at 375 and 320 pixels",True)
    t=doc.add_table(rows=1,cols=2);t.autofit=False
    for c in t.columns:c.width=Inches(3.3)
    for cell,width in zip(t.rows[0].cells,[375,320]):
        cell.width=Inches(3.3)
        cell.paragraphs[0].text=f'{width}-pixel viewport'
        cell.paragraphs[0].alignment=WD_ALIGN_PARAGRAPH.CENTER
        picture(f"{x['id']}_mobile_{width}.png",width=2.45,container=cell.add_paragraph(),crop=(.145,.255))
    caption(f"{x['id']} responsive controls and result; {x['observed']} at both widths. Display crop omits the page header and most booking cards; full captures are embedded.")
page();picture('campus_desktop.png',width=6.5);caption('Campus Checker desktop: capacity and Projector filtering, B220 selection, and explanation action.')
for width in [375,320]:
    page();p(f'Campus Checker at {width} pixels',True)
    t=doc.add_table(rows=1,cols=2);t.autofit=False
    for c in t.columns:c.width=Inches(3.3)
    for cell,crop,label in zip(t.rows[0].cells,[(0,.5),(.5,0)],['Upper half','Lower half']):
        cell.paragraphs[0].text=label;cell.paragraphs[0].alignment=WD_ALIGN_PARAGRAPH.CENTER
        picture(f'campus_mobile_{width}.png',width=2.25,container=cell.add_paragraph(),crop=crop)
    caption(f'Campus Checker {width}-pixel full-page screenshot displayed in two halves; original image embedded intact.')
for name,desc in [('github_pr1.png','PR #1 merged status and documentation scope'),('github_pr2.png','PR #2 merged status, correct closing references and independent reviewer'),('github_pr2_approval.png','Author response, Mark6374 approval and subsequent merge event'),('github_issue3.png','Issue #3 closed status and assigned owner'),('github_issue4.png','Issue #4 closed status and regression acceptance criteria'),('github_history.png','GitHub final main commit history')]:
    page();picture(name,width=6.5);caption(desc+'.')
page();h(14,'Repository Issue and PR Links')
for title,url in [('Repository','https://github.com/Thecool01/software-week14-group-work'),('Issue 3','https://github.com/Thecool01/software-week14-group-work/issues/3'),('Issue 4','https://github.com/Thecool01/software-week14-group-work/issues/4'),('PR 1','https://github.com/Thecool01/software-week14-group-work/pull/1'),('PR 2','https://github.com/Thecool01/software-week14-group-work/pull/2'),('Independent approval','https://github.com/Thecool01/software-week14-group-work/pull/2#pullrequestreview-6168914081'),('Final commit','https://github.com/Thecool01/software-week14-group-work/commit/d9d3cc47a233f06255b669890828f88eb9fe52e6')]:
    p(title+':');p(url)
p('Academic references: Lesson 13 - Software Engineering - Practice 6.pdf, slides 26, 27 and 29; Lesson 13 - Software Engineering - Lecture 6.pdf, sandbox discussion. The task request and repository AGENTS.md define the active permissions and acceptance criteria.')
doc.core_properties.title='Task 09 Resolve and Merge Safely'
doc.core_properties.subject='Smart Campus independent final verification'
doc.core_properties.author='Participant A'
doc.core_properties.keywords='Task 09, verification, Smart Campus, evidence'
output=ROOT/'Task_09_Resolve_and_Merge_Safely.docx';doc.save(output)
with zipfile.ZipFile(output) as z:
    media={hashlib.sha256(z.read(n)).hexdigest() for n in z.namelist() if n.startswith('word/media/')}
    missing=[p.name for p in (ROOT/'screenshots').glob('*.png') if hashlib.sha256(p.read_bytes()).hexdigest() not in media]
    assert not missing, missing
    audit={'embedded_unique_images':len(media),'screenshot_files':len(list((ROOT/'screenshots').glob('*.png'))),'missing_screenshots':missing,'figures':figure,'zip_integrity':z.testzip()}
(ROOT/'logs'/'docx_structure_check.json').write_text(json.dumps(audit,indent=2),encoding='utf8')
print(output);print(audit)
