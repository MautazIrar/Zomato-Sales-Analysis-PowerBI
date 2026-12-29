# GitHub publishing checklist

## Ready for review

- [x] Professional README with business context and measured findings.
- [x] Three dashboard preview images exported from the supplied PDF.
- [x] Original consolidated dashboard screenshot.
- [x] Dashboard PDF, final report and presentation.
- [x] Power BI link with access caveat.
- [x] Documentation of KPI intent, conceptual model, limitations and dataset availability.

## Before publishing publicly

- [ ] Confirm the dashboard link works for viewers outside the organization; test from a private browsing session or a separate account.
- [ ] Verify that the submitted project outputs may be published.
- [ ] Review reports, images and slides for sensitive data and author details.
- [ ] Confirm dataset redistribution permissions; do not publish restricted raw data or models that embed it.

## Optional technical additions when the original assets are available

- [ ] Original Power BI Desktop .pbix (subject to shareability).
- [x] Original dataset files located and validated privately.
- [ ] Authorized, reviewed public dataset access (never publish users.csv or raw credential fields).
- [ ] Original DAX measures and calculated columns.
- [ ] Data model screenshot and actual model relationships.
- [x] Actual source header data dictionary documented.
- [ ] Exact Power Query steps.
- [ ] Reconcile unusually large transaction values and table scope.

## Upload instructions

1. Extract the ZIP into a local folder.
2. Create a GitHub repository named `Zomato-Sales-Analysis-PowerBI`. Use private visibility until the public sharing checks above are complete.
3. Upload the **contents** of the extracted repository folder, so README.md is at the repository root.
4. Commit the files and confirm the README images and local file links render.
5. If public sharing is permitted, change repository visibility to public and pin it on your GitHub profile.

Suggested description: Power BI capstone analyzing Zomato sales, customer segments and restaurant performance.

Suggested topics: power-bi, dax, business-intelligence, data-analysis, dashboard, sales-analytics, customer-analytics.
