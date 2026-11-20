# Software Requirements Specification — SLFMS

## Functional requirements

1. A user can register, authenticate, and sign out.
2. An authenticated user can submit a Lost or Found report.
3. A report stores structured identity attributes, event information, contact information, image, and private verification details.
4. Visitors can search and filter approved or pending reports.
5. The matching engine scores Lost reports against Found reports.
6. The system stores match records with component scores and an overall score.
7. A claimant can submit an ownership verification answer.
8. An administrator can approve or reject claims.
9. Approved claims transition both matched reports to Returned.
10. Administrators can inspect records using Django Admin and a dashboard.
11. API clients can read and create item reports according to authentication permissions.

## Non-functional requirements

Security uses Django CSRF middleware, hashed passwords, ORM parameterization, role checks, and image validation. The app is maintainable through independent Django applications and can run on SQLite for demonstration or PostgreSQL for deployment. The matching score is deterministic and explainable for academic evaluation.
