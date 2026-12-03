import subprocess,json,hashlib,os
from pathlib import Path
root=Path(__file__).resolve().parent;repo=root.parent
copy=Path(os.environ['TEMP'])/'SmartCampus_Task09_Verification'/'merged'
def git(*args):return subprocess.check_output(['git',*args],cwd=repo)
ref=git('rev-parse','origin/main').decode().strip()
entries=git('ls-tree','-r','--name-only',ref).decode().splitlines()
mismatches=[]
newline_differences=[]
def normalized(data):return data.replace(b'\r\n',b'\n')
for file in entries:
    committed=git('show',ref+':'+file);tested=(copy/file).read_bytes()
    if normalized(committed) != normalized(tested):mismatches.append(file)
    elif committed != tested:newline_differences.append(file)
protected={}
for file in ['src/data/rooms.ts','package.json','package-lock.json']:
    old=git('show','72fbcd4:'+file);merged=git('show',ref+':'+file);actual=(copy/file).read_bytes()
    protected[file]={'baseline_sha256':hashlib.sha256(old).hexdigest(),'merged_sha256':hashlib.sha256(merged).hexdigest(),'tested_copy_raw_sha256':hashlib.sha256(actual).hexdigest(),'tested_copy_lf_normalized_sha256':hashlib.sha256(normalized(actual)).hexdigest(),'unchanged':old==merged and normalized(merged)==normalized(actual)}
result={'verified_sha':ref,'original_head':git('rev-parse','HEAD').decode().strip(),'tracked_diff':git('diff','--name-only').decode(),'status':git('status','--short').decode(),'archived_files_checked':len(entries),'archive_mismatches':mismatches,'protected_files':protected,'preexisting_tests_js_sha256':hashlib.sha256((repo/'tests.js').read_bytes()).hexdigest(),'pr2_is_ancestor':subprocess.run(['git','merge-base','--is-ancestor','8cd8b359991d63b00b14c085dac00e55acee871b',ref],cwd=repo).returncode==0}
(root/'logs'/'final_integrity.json').write_text(json.dumps(result,indent=2),encoding='utf8')
result['line_ending_conversion']={'description':'Git archive produced CRLF working files from LF Git blobs; comparisons normalize CRLF to LF only. No source content difference.','files':newline_differences}
(root/'logs'/'final_integrity.json').write_text(json.dumps(result,indent=2),encoding='utf8')
node=r'C:\Users\ishni\.cache\codex-runtimes\codex-primary-runtime\dependencies\node\bin\node.exe'
npm=r'C:\Program Files\nodejs\node_modules\npm\bin\npm-cli.js'
runtime={'node_executable':node,'node_version':subprocess.check_output([node,'--version']).decode().strip(),'npm_cli':npm,'npm_version':subprocess.check_output([node,npm,'--version']).decode().strip(),'invocation':'node_executable npm_cli <arguments after npm>','dependency_versions_modified':False}
(root/'logs'/'runtime_environment.json').write_text(json.dumps(runtime,indent=2),encoding='utf8')
assert not mismatches
assert not result['tracked_diff']
assert all(x['unchanged'] for x in protected.values())
print('All',len(entries),'archived tracked files match the verified commit; protected files unchanged; original tracked diff empty.')
