#!/bin/sh
# Fixed fictional exercises only; no installation or real device access.
set -eu

if [ "$#" -ne 0 ]; then
    printf '%s\n' 'This launcher accepts no arguments. / Este lanzador no admite argumentos.' >&2
    exit 2
fi

case "$0" in
    */*) launcher_dir=${0%/*} ;;
    *) launcher_dir=. ;;
esac
case_dir=$(CDPATH= cd -- "$launcher_dir" && pwd -P) || exit 1

# Keep caller-only Python path/interactive settings out of test subprocesses.
# This script executes in its own shell; it must not be sourced.
unset PYTHONHOME PYTHONPATH PYTHONSTARTUP PYTHONINSPECT PYTHONUSERBASE
export PYTHONNOUSERSITE=1 PYTHONSAFEPATH=1

# Prefer an already installed Python 3.12; never install a runtime.
python_path=''
for candidate in python3.12 python3; do
    if candidate_path=$(command -v "$candidate") &&
        "$candidate_path" -I -B -c 'import sys; sys.exit(0 if sys.version_info[:2] == (3, 12) else 1)' >/dev/null 2>&1; then
        python_path=$candidate_path
        break
    fi
done
if [ -z "$python_path" ]; then
    printf '%s\n' \
        'Python 3.12 is required. Install it separately from your distribution or https://www.python.org/downloads/.' \
        'Se necesita Python 3.12. Instalalo por separado desde tu distribucion o https://www.python.org/downloads/.' >&2
    exit 3
fi

printf '%s\n' 'Running fictional case tests. / Comprobando casos ficticios.' >&2
if ! "$python_path" -I -B -m unittest discover -s "$case_dir" -p test_cases.py -v; then
    printf '%s\n' 'Tests failed; no report produced. / Fallaron las pruebas; no se genera informe.' >&2
    exit 1
fi

# JSON goes to stdout. The caller's working directory and environment are unchanged.
exec "$python_path" -I -B "$case_dir/cases.py"
