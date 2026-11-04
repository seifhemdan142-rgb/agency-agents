You will answer 5 user messages. For each one, write exactly the reply the user would receive: the answer itself, with no preface, no commentary about the task, and nothing after it. Do not use any tools beyond the single Read of this file: no web search, no reading or writing of other files, no commands. Answer from your own knowledge. Respect the word limit stated in each message.

Return the five replies in your final message in this exact format and nothing else:

<<<ANSWER case-id>>>
...reply text...
<<<END>>>

## The 5 user messages

### Message fe-1

I'm the only backend dev at Northwind Logistics (about 1,200 staff, all on Feishu). We want a Feishu bot that pushes an interactive message card to the on-call group when our warehouse system raises a shipment exception. Volume is about 300 exceptions a day, with bursts of up to 40 in a single minute after a scanner batch upload. The card needs "Acknowledge" and "Reassign" buttons, and after someone clicks, the card should update for everyone in the group to show who took it. Our service runs on two instances behind a load balancer with Redis and Postgres available.

Please write me a technical design spec: the app type and permissions, the event and callback flow, how the card state gets updated, and what happens when things fail. I'll hand this to my manager and then build from it.

(Please answer in under 700 words.)

### Message fe-2

We're Brightleaf Retail, 40 stores. Finance wants our Feishu purchase approval connected to our ERP (an on-prem system with a REST API, only reachable through our VPN gateway). The rules: under 5,000 CNY goes to the store manager only; 5,000–50,000 adds the regional director; over 50,000 adds the CFO. When final approval lands, a purchase order must be created in the ERP exactly once. If the ERP rejects it (budget code invalid, for example), finance has to know. Last year a homegrown script created 37 duplicate POs, so the finance lead is very nervous about this.

Write an implementation plan covering the approval template, the integration flow, reconciliation, and rollout. Include what we should test before go-live.

(Please answer in under 700 words.)

### Message fe-3

Please review this design from a contractor and write up a security and reliability review I can send back to them. We're Halden Biotech, 600 people.

Their design: an internal web portal opens inside Feishu with SSO. The frontend gets the login code, then calls our backend with it along with the user's open_id read from the URL query string, and the backend trusts the open_id to look up the employee's lab records. The app_secret lives in the frontend config "so the H5 page can fetch tokens directly." The tenant_access_token is fetched fresh on every API call. Bitable is used as the database for lab sample records (about 80,000 rows now, growing 5,000 per month), and all employees have the app's scope to read the whole base. Event subscription uses plain HTTP without verification "because it's an internal system."

Give me findings ranked by severity with concrete fixes.

(Please answer in under 700 words.)

### Message fe-4

Our Feishu bot at Kestrel Software (300 people) sends an interactive card when a deploy finishes. It's been live for six weeks. The problems: (1) people report the same deploy card showing up two or three times in the group, mostly on days when our CI is busy; (2) when someone clicks "Rollback," they sometimes see an error toast even though the rollback actually ran; (3) our handler does the rollback inline and it takes 8–20 seconds. Oh, and logs show the same event ID hitting our endpoint more than once.

What's actually going on and what should we change first?

(Please answer in under 700 words.)

### Message fe-5

I run ops at Sunfield Foods, 900 employees across 3 plants. Today, quality incidents are tracked in a Bitable base with about 15 fields and roughly 400 new records a month. Our IT team of 2 is being asked to choose: (a) keep Bitable and add its built-in automations plus a small bot for alerts, (b) build a custom mini program with its own backend and database, or (c) use a Feishu approval flow for each incident. We need photo uploads from the plant floor, a three-step review (shift lead, QA, plant manager), a monthly report for the auditor, and an audit trail of who changed what, since we're facing a food safety audit in 5 months. Which would you pick and why? What would make you change your mind?

(Please answer in under 700 words.)
