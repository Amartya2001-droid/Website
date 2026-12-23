# Deployment checks

This repository is a static demonstration website. No backend, account, upload or payment flow is present. Do not collect sensitive or financial data without implementing authenticated server-side validation and storage.

The Netlify `_headers` policy disables form submission, plugin objects and framing, while leaving existing Bootstrap and map embeds usable. Verify response headers on your actual host; other hosts need equivalent configuration. Before reusing this older demo, review/update Bootstrap and Bootstrap Icons dependencies and test existing layouts. Do not assume static source review verifies deployment.

Run local static checks: `python test_security.py`. These tests do not contact third parties.
