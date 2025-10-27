# **Telegram Contact Exporter**

This Python script uses the Telethon library to log into your Telegram account and export your entire contact list (User ID, First Name, Last Name, Username, Phone Number) into a single CSV file.

## **Requirements**

* Python 3.7+  
* The Telethon library

## **Installation**

1. **Install the library:**  
   pip install telethon

2. **Get your Telegram API Credentials:**  
   * Go to [my.telegram.org](https://my.telegram.org) and log in.  
   * Click on "API development tools".  
   * Create a new application. You can fill in "App title" and "Short name" with anything (e.g., "My Contact Exporter").  
   * You will be given an api\_id and api\_hash. You **MUST** keep these secret.

## **How to Run**

This script is run from your terminal or command prompt. You must pass your API credentials as arguments.

**Basic Syntax:**

python contact\_exporter.py \<YOUR\_API\_ID\> \<YOUR\_API\_HASH\>

**Optional Flags:**

* \-o \<filename.csv\> or \--output \<filename.csv\>: Specify a name for the output file (Default: telegram\_contacts.csv).  
* \-s \<session\_name\> or \--session \<session\_name\>: Specify a name for the session file (Default: my\_session).

### **Example**

To export contacts to the default telegram\_contacts.csv file:

python contact\_exporter.py 12345678 "a1b2c3d4e5f6g7h8i9j0"

To export contacts to a custom file named my\_friends.csv:

python contact\_exporter.py 12345678 "a1b2c3d4e5f6g7h8i9j0" \-o my\_friends.csv

### **First-Time Login**

The first time you run the script, Telethon will need to authorize your account:

1. It will ask for your phone number. Enter it in international format (e.g., \+1234567890).  
2. Telegram will send you a login code. Enter the code.  
3. If you have 2FA enabled, it will ask for your password.

After this, the script will create a session file (e.g., my\_session.session). This file securely saves your session, so you **will not** have to log in again. **DO NOT** share this session file.
