import csv
import asyncio
import argparse
import sys
from telethon.sync import TelegramClient
from telethon.tl.functions.contacts import GetContactsRequest

async def main(api_id, api_hash, session_name, output_file):
    try:
        async with TelegramClient(session_name, api_id, api_hash) as client:
            if not await client.is_user_authorized():
                print("Client not authorized. Please log in.")
                phone = input('Enter phone number (e.g., +1234567890): ')
                await client.send_code_request(phone)
                await client.sign_in(phone, input('Enter code: '))
            
            print(f"Successfully logged in. Session saved to {session_name}.session")
            
            print("Fetching contacts...")
            result = await client(GetContactsRequest(hash=0))
            contacts = result.users
            
            print(f"Found {len(contacts)} contacts. Exporting to {output_file}...")

            with open(output_file, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(['User ID', 'First Name', 'Last Name', 'Username', 'Phone Number'])
                
                count = 0
                for contact in contacts:
                    writer.writerow([
                        contact.id,
                        contact.first_name or '',
                        contact.last_name or '',
                        contact.username or '',
                        contact.phone or ''
                    ])
                    count += 1
            
            print(f"\nDONE: Export complete! {count} contacts saved to '{output_file}'.")

    except Exception as e:
        print(f"\nAn error occurred: {e}", file=sys.stderr)
        print("Please check your API_ID and API_HASH.", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Export your Telegram contacts to a CSV file.")
    parser.add_argument("api_id", help="Your Telegram API ID")
    parser.add_argument("api_hash", help="Your Telegram API HASH")
    parser.add_argument(
        "-o", "--output", default='telegram_contacts.csv',
        help="Output CSV file name (default: telegram_contacts.csv)"
    )
    parser.add_argument(
        "-s", "--session", default='my_session',
        help="Session file name (default: my_session)"
    )
    
    args = parser.parse_args()

    try:
        int(args.api_id)
    except ValueError:
        print("Error: API ID must be a number.", file=sys.stderr)
        sys.exit(1)

    asyncio.run(main(args.api_id, args.api_hash, args.session, args.output))
