# Thunderbird Gmail Fix — 2026-09-24

## Root Cause
TB server2 (<email>) OAuth tokens empty in prefs.js:
- mail.server.server2.oauth2.access_token = ""
- mail.server.server2.oauth2.refresh_token = ""

No logon3.json password store exists in the profile. TB cannot persist OAuth tokens without it.

## Fix Applied
1. user.js created with: network.protocol-handler.external.https = false, idle.lastDailyNotification = false, notifications = false
2. Stale ImapMail dirs cleaned (imap.gmail.com.oldbig*, imap.gmail-1.com*)
3. key4.db and cert9.db verified present

## REMAINING ACTION (needs desktop interaction)
GadDesk must:
1. Launch Thunderbird
2. Click Gmail account or Inbox — should trigger OAuth2 in-app browser
3. Complete Google auth for <email>
4. Confirm messages load (INBOX should have 10+ messages)

## Verification
After auth: prefs.js should show non-empty oauth2.access_token, logon3.json created, INBOX file >1MB, message count shows in folder pane.
