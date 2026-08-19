# SSO login loop

**Tags:** sso, authentication, login  

After IdP certificate rotation, desktop clients may loop on login until local session state is cleared.

## Steps
1. Fully quit the app (not only close the window).
2. Clear browser cookies for the SSO domain.
3. Sign in again with SSO.
4. If still failing, collect the exact error string and IdP provider name.
