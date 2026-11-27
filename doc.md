1) Service level Indicators (SLI) Def: 
   Metric Def: Percentage of valid login API requests that return a successful HTTP response (HTTP 2xx,such as '200 ok') compared to the total number of valid login API requests received (excluding client side malfunctions, while counting server side '5xx' errors and timeouts as failures)

   SLI Formula:
   Availability SLI(%) = (Total successful login request/Total valid login requests)*100


2) Service Level Objective (SLO) Target 
  Def: It is the Objective that is followed, if the SLO target percentage is 99.9% then atleast 99.9% of all the valid login requests made must succeed with an HTTP 2xx status code, over the measurement period.


3) Error Budget Calculation :
   The error budget represents the maximum allowable unrealiability.

   Error Budget(%)= 100 - (SLO Target).


4) Error Budget Usage and Exhaustion Policy:
   How the error budget is used:
   - Balancing Velocity vs Reliability: When error budget remains (>0) the team can safely ship new login features, run controlled experiments, and perfoem routine depolyments.
   - Release Gate Enforcement: Automated CI/CD pipeines integrate an error budget based release gate that checks remaining error budget before approving deployments.
   
   What Happens if the Error budget is Exhausted.
   - Feature Freeze: All non-critical feature releases and risky changes to api are immediately paused.
   - Focus shifts to reliability: Only security patches, incidents mitigations, bug fixes, and resiliency improvements are permitted until the error budget recovers.
   - Blameless Postmorten: Following core SRE core cultural practice, "no individual is blammed" for budget exhaustion, instead the team conducts a blamless postmorten focused strictly on systemic improvement (such as automating rollbacks )
