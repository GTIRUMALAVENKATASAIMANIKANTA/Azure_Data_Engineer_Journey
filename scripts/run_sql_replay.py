#!/usr/bin/env python3
"""Run all 13 SQL learning scripts in a fresh, disposable local database."""
import argparse
import getpass
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import uuid

ROOT = Path(__file__).resolve().parents[1]
FILES = [
    'day01_sql_foundations.sql', 'day02_sql_data_quality.sql',
    'day03_sales_reporting.sql', 'day04_sql_joins.sql',
    'day05_subqueries.sql', 'day06_cte_fundamentals.sql',
    'day06_cte_customer_reporting.sql', 'day06_multiple_ctes.sql',
    'day06_cte_left_join.sql', 'f01_f09_foundations.sql',
    'f10_null_handling.sql', 'f11_f22_foundations.sql',
    'day06_advanced_sql.sql',
]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--user', default='sa', help='Local SQL login')
    args = parser.parse_args()
    sqlcmd = shutil.which('sqlcmd')
    if not sqlcmd:
        raise SystemExit('sqlcmd not found in PATH.')
    database = 'RetailOps360_Replay_' + uuid.uuid4().hex[:12]
    sql_dir = ROOT / 'sql'
    setup = (sql_dir / '00_replay_setup.sql').read_text(encoding='utf-8')
    validation = (sql_dir / '99_replay_validation.sql').read_text(encoding='utf-8')
    prepared = []
    for filename in FILES:
        original = (sql_dir / filename).read_text(encoding='utf-8')
        # Redirect the single database switch in every audited original.
        if len(re.findall(r'^\s*USE\s+[^;\r\n]+;', original, re.M | re.I)) != 1:
            raise SystemExit(f'{filename}: unexpected database switch count; review manually.')
        content, count = re.subn(r'^[ \t]*USE[ \t]+RetailOps360[ \t]*;[ \t]*$',
                                 f'USE [{database}];', original, flags=re.M | re.I)
        if count != 1:
            raise SystemExit(f'{filename}: expected USE RetailOps360; not found.')
        # Fail closed if a new script adds an explicit reference to original DB
        # or a sqlcmd include/command that could escape the replay database.
        sql_text = re.sub(r'(?m)^[ \t]*--[^\r\n]*', '', content)
        if (re.search(r'(?im)^[ \t]*:', content)
                or re.search(r'(?i)(?<!\w)(?:\[RetailOps360\]|"RetailOps360"|RetailOps360)\s*\.', sql_text)):
            raise SystemExit(f'{filename}: unexpected database reference or sqlcmd directive.')
        prepared.append((filename, content))
    password = getpass.getpass('Local SQL Server password (hidden): ')
    env = os.environ.copy()
    env['SQLCMDPASSWORD'] = password
    del password
    logs = ROOT / 'logs'
    logs.mkdir(exist_ok=True)
    log = logs / f'{database}.log'
    # One fresh local database per run. Do not automatically drop any database.
    # -C trusts the local dev server certificate; do not use for production.
    base = [sqlcmd, '-S', 'localhost', '-U', args.user, '-C', '-b', '-r', '1']
    print(f'Replay database: {database}\nLog: {log.relative_to(ROOT)}', flush=True)
    def execute(label, content, target):
        with tempfile.TemporaryDirectory(prefix='retailops_replay_') as tmp:
            file = Path(tmp) / 'run.sql'
            file.write_text(content, encoding='utf-8')
            with log.open('a', encoding='utf-8') as out:
                out.write(f'\n===== {label} =====\n')
                out.flush()
                result = subprocess.run(base + ['-d', target, '-i', str(file)], env=env,
                                        stdout=out, stderr=subprocess.STDOUT, check=False)
                out.write(f'\nEXIT CODE: {result.returncode}\n')
            if result.returncode:
                print(f'FAIL: {label} (exit {result.returncode}); see {log.relative_to(ROOT)}')
                raise SystemExit(result.returncode)
            print(f'PASS (execution): {label}', flush=True)
    # Fixed placeholder substituted only with our generated alphanumeric name.
    execute('00_replay_setup.sql', setup.replace('$(ReplayDatabase)', database), 'master')
    for filename, content in prepared:
        execute(filename, content, database)
    execute('99_replay_validation.sql', validation, database)
    print(f'ALL {len(FILES)} LEARNING SCRIPTS EXECUTED; FINAL CHECKS PASSED.')
    print('Individual output rows still require comparison against notes.')
    print(f'Disposable database retained for inspection: {database}')

if __name__ == '__main__':
    main()
