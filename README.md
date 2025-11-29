1. [Optional] Use Flox to get Python
2. `pants test company/lib/postgrest/main_test.py`

Replicated with Python 3.13.9 on local and 3.13.6 in Docker environment

```
pants-debug pants test company/lib/postgrest/main_test.py
11:34:08.91 [INFO] Completed: Scheduling: Run Pytest for company/lib/postgrest/main_test.py:tests
11:34:08.91 [ERROR] Completed: Run Pytest - company/lib/postgrest/main_test.py:tests - failed (exit code 2).
============================= test session starts ==============================
platform darwin -- Python 3.13.9, pytest-8.4.1, pluggy-1.6.0
rootdir: /private/var/folders/lf/tr4gz0k514lf165m8gcg73yw0000gn/T/pants-sandbox-E8yydx
plugins: anyio-4.12.0, xdist-3.8.0, cov-6.2.1
collected 0 items / 1 error

==================================== ERRORS ====================================
_____________ ERROR collecting company/lib/postgrest/main_test.py ______________
ImportError while importing test module 'company/lib/postgrest/main_test.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/nix/store/xcjk9ill54kjk8mzgq6yydnx9015lidg-python3-3.13.9/lib/python3.13/importlib/__init__.py:88: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
company/lib/postgrest/main_test.py:1: in <module>
    from supabase import AuthRetryableError
/Users/mfairley/.cache/pants/named_caches/pex_root/venvs/1/s/de7ecef2/venv/lib/python3.13/site-packages/supabase/__init__.py:1: in <module>
    from postgrest import APIError as PostgrestAPIError
E   ImportError: cannot import name 'APIError' from 'postgrest' (company/lib/postgrest/__init__.py)
- generated xml file: company.lib.postgrest.main_test.py.tests.xml -
=========================== short test summary info ============================
ERROR company/lib/postgrest/main_test.py
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
=============================== 1 error in 0.06s ===============================
```