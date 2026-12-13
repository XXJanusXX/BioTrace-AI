# Backend

The backend boundary is reserved for API and workflow services.

**Deployment decision pending:** PythonAnywhere runtime support, supported web-server interfaces, scheduled-task limits, outbound network policy, and plan-specific constraints must be verified before selecting Flask, FastAPI, or another deployment adapter.

Scientific logic must remain in the `biotrace/` package and must not depend on a particular web framework.
