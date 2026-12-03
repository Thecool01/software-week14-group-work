import subprocess, time, json, os, sys
from pathlib import Path

root = Path(__file__).resolve().parent
sys.stdout.reconfigure(encoding='utf-8',errors='replace')
checkout = Path(os.environ['TEMP']) / 'SmartCampus_Task09_Verification' / 'merged'
commands = [('npm_ci', 'npm ci'), ('npm_test', 'npm test'), ('typecheck', 'npm run typecheck'), ('lint', 'npm run lint'), ('build', 'npm run build'), ('focused_regression', 'npm test -- src/lib/availability.duration-feedback.test.ts')]
results = []
env = os.environ.copy()
env['PATH'] = r'C:\Users\ishni\.cache\codex-runtimes\codex-primary-runtime\dependencies\node\bin' + os.pathsep + env['PATH']
env['NO_COLOR'] = '1'
for name, command in commands:
    start = time.perf_counter()
    begun = time.strftime('%Y-%m-%dT%H:%M:%S%z')
    p = subprocess.run([r'C:\Users\ishni\.cache\codex-runtimes\codex-primary-runtime\dependencies\node\bin\node.exe', r'C:\Program Files\nodejs\node_modules\npm\bin\npm-cli.js', *command.split()[1:]], cwd=checkout, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    elapsed = time.perf_counter() - start
    output = p.stdout.decode('utf-8', errors='replace')
    result = {'command': command, 'cwd': str(checkout), 'started_at': begun, 'duration_seconds': round(elapsed, 3), 'exit_code': p.returncode, 'log': name + '.txt'}
    (root / 'logs' / (name+'.txt')).write_text(json.dumps(result,indent=2)+'\n\n'+output,encoding='utf-8')
    results.append(result)
    (root / 'logs' / 'command_results.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
    print(json.dumps(result),flush=True)
    print(output[-2400:],flush=True)
