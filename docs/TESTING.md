# Testing Report

The automated suite uses pytest-django and covers account registration/login, report creation, search-ready persistence, and a high-confidence multi-factor match score.

Recommended next test layers for deployment are integration tests for notification delivery, claim approval, image MIME validation, authorization boundaries, API permissions, SQL injection payloads, and performance tests with seeded reports.
