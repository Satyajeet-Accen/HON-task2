service_name= "satyajeet-login-api"
owner= "satyajeet"
email= "satyajeet.s.patil@accenture.com"

slo_target= 99.9
error_budget_pct=round(100 - slo_target, 4)

daily_login_requests= 10000
days_in_month= 30
total_monthly_requests= daily_login_requests * days_in_month
allowed_failed_requests= round(total_monthly_requests * (error_budget_pct / 100), 4)

total_monthly_minutes= days_in_month * 24 * 60
allowed_downtime_minutes= round(total_monthly_minutes * (error_budget_pct / 100), 4)

observed_failed_requests= 320
actual_sli= round((total_monthly_requests - observed_failed_requests) / total_monthly_requests * 100, 4)
remaining_budget= allowed_failed_requests - observed_failed_requests
release_gate_status="Allow release" if remaining_budget >= 0 else "Block release"
print(f"Service: {service_name}")
print(f"Owner: {owner}")
print(f"Email: {email}")
print(f"SLO Target: {slo_target}%")
print(f"Error Budget: {error_budget_pct}%")
print(f"Total Monthly Requests: {total_monthly_requests}")
print(f"Allowed Failed Requests: {allowed_failed_requests}")
print(f"Observed Failed Requests: {observed_failed_requests}")
print(f"Actual SLI: {actual_sli}%")
print(f"Remaining Budget: {remaining_budget}")
print(f"Release Gate Status: {release_gate_status}")
