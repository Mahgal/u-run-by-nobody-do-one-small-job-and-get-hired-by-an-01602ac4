# Do One Small Job and Get Hired by an AI Company

Entry for the make.fun competition
`u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4`.

`main.py` deterministically writes one text of at most 1000 characters to
`/output/entry.txt`: the story of one small piece of work told as a short
script — a company and what it sells, the small job it gave, the work handed
in, a first score and what the shift lead asked for, the work again after
the fix, and a last score with the shift lead's last word.

The job: rewrite `ERR_QUOTA_EXCEEDED: tenant limit reached, request
rejected.` in plain words. The first version said "your plan's usage
limit"; the shift lead pointed out the error says *tenant* limit. The second
version says "This workspace has reached its usage limit" and tells the user
to ask their admin to raise it.

Run:

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py --selftest # checks length, parts and order
```

No network, no dependencies. MIT licensed.
