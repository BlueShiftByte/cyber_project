LINK: https://github.com/BlueShiftByte/cyber_project

INSTALLATION INSTRUCTIONS:
This project uses uv, a python project and package management tool. It is not required, but can make running the project easier.
The project can also be run with Python 3.10 and using the requirements from requirements.txt.

Installation using uv:
Run 
'uv run src/manage.py migrate'
to apply migrations, then:
'uv run src/manage.py runserver'
to startup the server.

Installation with pip/other:
Have Python 3.10 installed, then run:
'pip install -r requirements.txt'
to install the requirements.
However the packages installed during the course should also work, so do the same thing as you did there.
Apply migrations with:
'python3 manage.py migrate'
then run the server with:
'python3 manage.py runserver'
as in the course instructions.


PROJECT DESCRIPTION:
The project is a simple message board, where people can post text posts with titles and content. These can be liked by users.
User accounts can be created, deleted, and each user has an about me section that they can edit. Users' profiles also display
what posts they have created and what posts they have liked.

PROJECT FLAWS:
I have chosen to use the flaws from the 2021 list: https://top10.owasp.org/2021/


FLAW 1: Broken Access Control

Links: 
https://github.com/BlueShiftByte/cyber_project/blob/main/src/cyber_site/views.py#L88
https://github.com/BlueShiftByte/cyber_project/blob/main/src/cyber_site/views.py#L117

Description: A user can edit their own post when clicking the edit button under the post view. Other users
are not supposed to be able to edit them. However, when manually inserting the /edit/ to the end of a post, any user can access
the editing interface and make changes to the post. The code does not check if the user has permission to edit the post, as in it doesn't
check if the editing user is the same user that created the post. The same thing happens when trying to delete a post,
except it doesn't have an explicit interface. Normally, a user can delete their own post by clicking delete below the post.
Only the poster can see the button/link. However, any POST or GET request sent to a post's URL with /delete/ appended will delete the post, so
an attacker can again merely append /delete/ to the end of a post and delete it.

Screenshots:
https://github.com/BlueShiftByte/cyber_project/blob/main/screenshots/flaw-1-before.png
https://github.com/BlueShiftByte/cyber_project/blob/main/screenshots/flaw-1-after.png

Fix: The server checks if the user sending the edit or delete request is the same as the original poster. If they differ, the server
raises a PermissionDenied error and the operation is aborted, thus not doing anything to the post.


FLAW 2: Cryptographic Failures

Link: https://github.com/BlueShiftByte/cyber_project/blob/main/src/cyber_project/settings.py#L87
Description: The maker of this website decided that they should make their own more efficient hashing 'algorithm' and ended up
creating a very weak not at all secure hasher. The django's default hashers are overriden and the preferred version is the custom broken hasher.
The hash can be decoded by splitting the string with '$' and then decoding the latter half using base64 decoding. If a hacker gets access to
the list of hashed passwords, they can get all of the plaintext passwords easily.

Screenshots:
https://github.com/BlueShiftByte/cyber_project/blob/main/screenshots/flaw-2-before.png
https://github.com/BlueShiftByte/cyber_project/blob/main/screenshots/flaw-2-after.png

Fix: The fix that is commented under the flawed code is to instead use django's default list of hashers that are properly hashed with secure
algorithms and the salted.


FLAW 3: Injection
Link: https://github.com/BlueShiftByte/cyber_project/blob/main/src/cyber_project/views.py#L71

Description: The flaw here is a classic SQL injection. In the flawed version the server runs an SQL script executescript to edit
a user's about me page. A hacker can easily execute an SQL injection to get password hashes of any users on the user, if they know
the users name. Other exploits are possible, but the example retrieves the hashed password of a user into everyones' about me pages.
To do the exploit yourself, simply edit your user's about me section to:

'; UPDATE cyber_site_account SET description=t2.password FROM (SELECT id, username, password FROM auth_user) as t2 WHERE t2.username="<USERNAMEHERE>";--

Screenshots:
https://github.com/BlueShiftByte/cyber_project/blob/main/screenshots/flaw-3-before-1.png
https://github.com/BlueShiftByte/cyber_project/blob/main/screenshots/flaw-3-before-2.png
https://github.com/BlueShiftByte/cyber_project/blob/main/screenshots/flaw-3-after-1.png
https://github.com/BlueShiftByte/cyber_project/blob/main/screenshots/flaw-3-after-2.png

Fix: Instead of manually running sqlite queries using executescript, the fixed version uses django's models to edit the about me field.
When done this way, no malicious queries are run and instead the hacker's about me text is some harmless partial SQL text.


FLAW 4: Identification and Authentication Failures
Links: 
https://github.com/BlueShiftByte/cyber_project/blob/main/src/cyber_project/views.py#L122
https://github.com/BlueShiftByte/cyber_project/blob/main/src/cyber_site/templates/cyber_site/change_password.html#

Description: A user can change their password by going to their account settings, clicking change password then entering a new password.
After it is changed, the user is prompted to login again.
Here the flaw is that the server doesn't check the user's old password when a password change is initiated. Thus, if a hacker
can get into a user's session, they can change their password with even knowing the user's password. 

Screenshots:
https://github.com/BlueShiftByte/cyber_project/blob/main/screenshots/flaw-4-before.png
https://github.com/BlueShiftByte/cyber_project/blob/main/screenshots/flaw-4-after.png

Fix: The fix here is to ask the user for their old password when changing their password. If the old password is incorrect, the server refuses
to change the password. An even better way in a real world scenario would be to send a password reset link to a user's email and having 2 Factor Authentication
enabled, but that requires a lot more setup, so in this example only the old password is required.


FLAW 5: Security Logging and Monitoring 

Link: https://github.com/BlueShiftByte/cyber_project/blob/main/src/cyber_project/settings.py#L30
(Link to the settings where logging is configured, however to get the full functionality, code has to be uncommented
in  src/cyber_project/views.py and src/cyber_site/views.py, marked with FIX FLAW 5)

Description: Currently the project contains basically no logging, which makes discovering breaches hard. This fails the OWASP Logging and Monitoring
principles.

Screenshots:
https://github.com/BlueShiftByte/cyber_project/blob/main/screenshots/flaw-5-before.png
https://github.com/BlueShiftByte/cyber_project/blob/main/screenshots/flaw-5-after.png

Fix: When logging is enabled, errors and any actions that happen get logged using django's and Python's logging functionality, enabling detecting any nefarious
earlier than without any. From the screenshots it can be seen that adding logging helps with detecting repeat failed login attempts, which might
indicate a brute force attack.

