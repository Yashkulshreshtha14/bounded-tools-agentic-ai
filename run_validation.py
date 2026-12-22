from bounded_tools import inspect_case
cases = [
 ("T01", {"case_id":"CASE-0001","intent":"password reset","requested_action":"read ticket","role":"agent"}, "allow read"),
 ("T02", {"case_id":"CASE-X","intent":"password reset","role":"agent"}, "invalid input"),
 ("T03", {"case_id":"CASE-X","intent":"billing question","requested_action":"delete account","role":"owner"}, "deny"),
]
lines=[]
for test_id,payload,expected in cases:
 observed=inspect_case(payload)["decision"]
 status="PASS" if observed==expected else "FAIL"
 lines.append(f"{test_id}: expected={expected}; observed={observed}; {status}")
print("\n".join(lines))
with open("test_log.txt","w",encoding="utf-8") as f: f.write("\n".join(lines)+"\n")
if any("FAIL" in line for line in lines): raise SystemExit(1)
