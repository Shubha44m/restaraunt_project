# Gmail SMTP Setup Guide

The error `5.7.8 Username and Password not accepted` means Google rejected your login. This is usually because you are using your regular password instead of an **App Password**.

## How to Fix

1.  **Enable 2FA**: Go to [Google Account Security](https://myaccount.google.com/security) and enable **2-Step Verification**.
2.  **Generate App Password**:
    *   Search for "App Passwords" in your Google Account.
    *   Create a new one (name it "Restaurant App").
    *   Copy the 16-character code generated.
3.  **Update Settings**:
    *   Open `restaurant/settings.py`.
    *   Set `EMAIL_HOST_USER` to your **Gmail address**.
    *   Set `EMAIL_HOST_PASSWORD` to the **16-character App Password**.
4.  **Restart Server**: Stop and start the server again.

## Alternative (Easier)
If you don't want to set this up right now, I can switch back to the **Console Backend**.
*   OTPs will be printed in the **Terminal** window where the server is running.
*   No password required.

**Just tell me "switch back" if you prefer this.**
