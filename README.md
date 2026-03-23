# Discord Notification Bot

A simple Discord bot that sends a direct message to the bot owner whenever a new member joins the server.

## Features
- Detects when a member joins the server using `on_member_join`.
- Sends a DM to the configured `OWNER_ID` with the new member's username and ID.

## Prerequisites
- Python 3.9 or higher
- A Discord Bot Token (created via the [Discord Developer Portal](https://discord.com/developers/applications))
- Server Members Intent enabled in the Discord Developer Portal for your bot.

## Setup Instructions

1. **Clone or Download the Repository**
   Make sure all files are in the same folder.

2. **Set up a Virtual Environment (Optional but Recommended)**
   ```sh
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```sh
   pip install -r requirements.txt
   # OR
   pip install discord.py python-dotenv
   ```

4. **Configure Environment Variables**
   - Copy `.env.example` to a new file named `.env`.
   - Open `.env` and fill in your details:
     - `DISCORD_BOT_TOKEN`: Your bot's secret token.
     - `OWNER_ID`: Your personal Discord User ID (Enable Developer Mode in Discord, right-click your profile, and click "Copy User ID").

5. **Run the Bot**
   ```sh
   python bot.py
   ```

## Example Usage
When a user named `CoolUser#1234` with ID `987654321` joins:
The bot owner will receive a DM saying:
`New member joined: @CoolUser (ID: 987654321)`

## Permissions Required
When inviting the bot to your server, it needs the following permissions/settings:
- **Intents**: The "SERVER MEMBERS INTENT" must be toggled ON in the Developer Portal.
- **Permissions**:
  - Read Messages / View Channels (to see members)



How to "Invite" the Bot to your Server
Since you are in the Developer Portal already:

In the left sidebar, click OAuth2, then select URL Generator.

Under Scopes, check the box that says bot.

Under Bot Permissions, check the permissions it needs (for this code, Send Messages and Read Messages/View Channels are enough, but you can pick Administrator for testing).

A URL will appear at the bottom. Copy that link and paste it into your browser.

Select your server from the list and click Authorize.