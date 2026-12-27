# Privacy policy

Last updated 27 December 2026

## Who we are and what this covers

scotmesh.net and the services in this policy are run by **Alex (MM7ROQ)**, a private individual and unpaid volunteer, who is the data controller for all of them. They are not run by a company, charity or other organisation. Contact: **[contact@scotmesh.net](mailto:contact@scotmesh.net)**.

This policy covers every website and service under scotmesh.net:

| Service | What it does |
| --- | --- |
| scotmesh.net | The main site, linking the networks |
| login.scotmesh.net | Your ScotMesh account: one sign-in for Stream, Beacon, CoreScope, ScotMesh Alerts and the wiki |
| meshcore.scotmesh.net | MeshCore guides, settings, peers, the Quick setup flasher and the Wrapped review |
| meshtastic.scotmesh.net | Meshtastic guides, network statistics and the Wrapped review |
| wiki.scotmesh.net | The ScotMesh wiki |
| corescope.scotmesh.net | Live MeshCore network activity: nodes, packets, channels and maps, with optional accounts |
| beacon.scotmesh.net | A second view of MeshCore activity, with repeater health and optional accounts |
| map.scotmesh.net, the coverage map | Live and historic coverage maps, and a planner whose plans you can share by link |
| reach.scotmesh.net | The reach checker: send a code from your radio and see which observers heard it, with results you can share by link |
| mqtt.scotmesh.net | Our MQTT server: observers send it what they hear, and our tools read from it |
| stream.scotmesh.net | ScotMesh Stream: the public MQTT feed, web API and AI app connection with accounts, and node and observer removal |
| ScotMesh Alerts | Discord messages when a repeater you watch goes quiet, signed in with your ScotMesh account |
| status.scotmesh.net | Whether each of our services is up |

It doesn't cover the radio network itself. We don't control other people's radios, what they transmit or who hears it over the air; this policy applies once data reaches our services. Discord, Facebook, MeshFlow, GitHub and other sites we link to have their own policies.

## How mesh data reaches us

What a radio transmits can be heard by anyone in range. As with amateur radio's APRS, what's on air is treated as public: if you don't want something published, don't transmit it.

Most of our data comes from **observers**: listening stations run by volunteers that report the traffic they hear to our MQTT server. So we may hold data about your radio even if you have never visited our websites.

- **Adverts** carry a node's name, public key, role and, if you set one, its location. They are the main data we can link to a particular radio.
- **Public channels** (hashtag channels and others with publicly known keys) can be read by anyone, so we store and display their messages, with the nickname the sender chose.
- **Direct messages and private channels** are encrypted. We may store the encrypted packets and their routes, but we hold no keys and can't read them.
- **Routes** record the repeaters a packet passed through, usually as short codes that several nodes share.

A node name, or a location set at your home, can identify you. We show locations as your radio broadcasts them.

## What we collect

| If you… | We may hold |
| --- | --- |
| Have a radio an observer hears | Node name, public key, role, advertised location, when it was heard, the routes its packets took and signal strength |
| Post on a public channel | The message, the nickname shown with it, and when it was heard |
| Send a direct or private message | The encrypted packet and its routing details, never the readable content |
| Run an observer | Its name, public key, area code, status, the packets it reports and its IP address; monitoring keys, if it uploads them for repeater polling |
| Run a repeater we poll | Battery level and other health readings |
| Have a ScotMesh account | Your name, email address, a hashed password, and if you link Discord: your Discord ID, username, picture and whether you're in the ScotMesh Discord server. Also which of our services you have signed in to and when, each signed-in browser with its IP address, and a history of changes to the account |
| Sign up for ScotMesh Stream | Your name, email address, what the feed is for (and a website or app link if you give one), a hashed password, when you agreed to the terms, and the IP address and time of each connection |
| Use the Stream web API | When your key was made and last used, and how many requests you make each day. The key itself is kept only as a one-way hash |
| Connect an AI app, such as Claude or ChatGPT, to Stream | The app's name, when you connected it and last used it, and how many lookups it makes each day. We also keep each lookup the app makes, meaning the tool it used and what it looked for, so we can improve the tools and the answers they give. We never see what you type to the app. Its access token is kept only as a one-way hash |
| Remove a node or observer | Its public key, a removal ID and a record of each step; your email address, only if you ask for a receipt |
| Make a Beacon account | Your username, display name, email address, a hashed password, when you signed up and last signed in, and for each signed-in device its IP address, browser or app name and times. If you use them: your saved map pins and range, and the repeaters you ask for health readings with their guest passwords, stored encrypted |
| Make a CoreScope account | Your display name, email address, a hashed password, when you signed up and last signed in, your signed-in devices, your synced settings (such as favourite nodes and saved filters), the repeaters you claim and the details you give for them, a history of actions on your account, and a record of each email we sent you |
| Use ScotMesh Alerts | Your Discord ID, username and avatar, sign-in times, the nodes you watch with their battery readings and settings, and every alert sent to you |
| Have a wiki account | Username, your edits, and an email address if you add one |
| Send a reach checker code | The code and message, the nickname shown with it, and which observers heard it, when, how strongly and by what route |
| Share a coverage plan | The plan: repeater positions, labels and any notes you wrote |
| Ask for a copy of your data | Your request, how we checked it was you, and the copy we made; if we email it to you, the address we send it to |
| Email us | Your email address and what you wrote |
| Visit any of our websites | IP address, pages requested, time and browser type, in server logs |

The Quick setup flasher runs in your browser: the settings you choose go to your radio, not to us. When it downloads firmware through our server, that server sees your IP address.

We never ask for a radio's private key. To prove a node is yours, Stream asks the node to transmit a one-time name or sign a message.

### Cookies and outside content

ScotMesh accounts, the wiki, Stream, Beacon, CoreScope and ScotMesh Alerts use a cookie to keep you signed in. Our map tools and the reach checker may save display settings and your past checks in your browser. We don't use advertising or tracking cookies.

Some pages load maps, fonts or code from other companies, including CARTO, OpenFreeMap, OpenStreetMap, Esri, Google Fonts and unpkg. Those companies receive your IP address when your browser fetches that content.

## Why we use it and our lawful basis

We use this data to run our websites, maps, alerts and MQTT feeds, and to keep them working and safe.

| Purpose | Lawful basis under UK GDPR |
| --- | --- |
| Showing network activity, public channel messages and coverage | Legitimate interests: giving the community useful tools built from what is already on air |
| Sharing the live feed, the last 7 days of packets and AI app lookups through ScotMesh Stream | Legitimate interests: letting others build maps, apps and research from public radio data |
| Keeping the lookups AI apps make through Stream for a short time | Legitimate interests: finding out what fails or is missing, so we can improve the tools and the answers they give |
| Knowing who has a Stream login and why, and ending access after misuse | Legitimate interests: accountability for the feed |
| Removing nodes and observers, sending removal receipts and keeping a record of each removal | Legal obligation and legitimate interests: honouring your rights and being able to show we did |
| Providing a ScotMesh account, a Stream login, a Beacon or CoreScope account, alerts or a wiki account you signed up for, and keeping the plans you share | Contract: providing the service you asked for |
| Giving you a copy of your data and keeping a record that we did | Legal obligation |
| Keeping servers secure and preventing abuse | Legitimate interests: protecting the services |
| Answering your emails | Legitimate interests: replying to you |

Where we rely on legitimate interests, you can object (see [Your choices and rights](#your-choices-and-rights)). We don't make automated decisions that have legal or similarly significant effects on you.

## Who can see it and who we share it with

Mesh data on our websites and maps is open to anyone on the internet. Account details, email addresses, passwords, IP addresses, server logs, monitoring keys and alert settings are never published. Two exceptions you choose: on CoreScope, the display name of each person who claims a repeater, and of the last person to edit its details, is shown on that repeater's page; and anyone with a shared plan's link can open it.

- **ScotMesh Stream readers.** Anyone who signs up and agrees to the terms can read the live feed, and look back over the last 7 days through the web API: node names, public keys, locations, routes, signal details, observer status, public channel messages and encrypted packets. Removed nodes and observers are filtered out. Readers may keep their own copies, which we don't control; our terms ask them not to misuse the data or try to decrypt messages they don't already have the key for, such as private group chats.
- **AI apps people connect.** Someone with a Stream account can let an app such as Claude or ChatGPT look things up for them: node names, public keys, locations and activity, observers, routes, and public channel messages with the sender's name, back to August 2026. What it looks up goes to the company that runs the app, under that company's own terms. A removed node is left out.
- **Hosting providers.** Our servers are hosted by Contabo, in the UK, and the Online Amateur Radio Community (OARC).
- **Proton.** Our email, including account confirmations and password resets for ScotMesh accounts, Stream, Beacon and CoreScope, removal receipts and copies of your data, is sent and stored by Proton AG in Switzerland.
- **Discord.** You can link Discord to your ScotMesh account or sign in with it; Discord then tells us your ID, username, picture and email, and whether you're in the ScotMesh Discord server. ScotMesh Alerts sends your alerts as Discord messages, so turning on Alerts adds you to the ScotMesh Alerts Discord server.
- **Authorities,** if the law requires it.

We don't sell personal data or share it for advertising.

Some recipients are outside the UK: Proton in Switzerland, which the UK recognises as giving adequate protection, Discord in the United States, and Stream readers, and the AI apps they connect, anywhere. Public pages can be read from any country.

## How long we keep it

We keep packets, including public channel messages, for up to 12 months, so coverage can be compared across the seasons. They are then deleted automatically.

| Data | Kept for |
| --- | --- |
| Packets and channel messages in CoreScope and Beacon | Up to 12 months |
| Repeater health readings in Beacon | 31 days |
| Summary statistics in Beacon | Up to 12 months |
| Node records | 12 months after the node was last heard |
| Observer records | Until the observer is removed |
| ScotMesh account, its history and the services you used | Until you delete it (Delete account on login.scotmesh.net). Its history then stays, linked only to the account number |
| ScotMesh signed-in browsers | Until you sign out, or 30 days unused |
| A ScotMesh sign-up whose email was never confirmed | Until its confirmation link runs out after a day |
| Stream account: name, email, purpose, terms agreed | While the account is open, then 12 months. An account whose login and API key go unused for 12 months is closed |
| Stream connection records (IP address and times), daily counts of web API requests and AI app lookups, and a log of changes to your account | 12 months |
| Packets, battery readings and node details in the Stream web API, copied from Beacon | Packets and readings 7 days; node details as in Beacon |
| The lookups your AI app makes through Stream | 30 days, or until you close your Stream account if that's sooner |
| Daily summaries of repeaters' batteries and links, made from that copy | 12 months |
| A removed node's or observer's data | Hidden at once, deleted at 04:00 UK time at least 7 days later |
| A removed node's public key | As long as it stays removed, so it stays filtered out |
| Removal ID and record of each step | 12 months after the removal finishes |
| Your email address for a removal receipt | Until the final receipt is sent, then deleted |
| Deleted rows, saved in case a deletion goes wrong | 24 hours |
| Website server logs | About 14 days |
| MQTT server logs | Until overwritten; capped by size, not time |
| Beacon account, its devices, pins and readings requests | Until you delete it. A sign-up never confirmed is removed after a week. Devices stay signed in for 30 days of not being used, and the app for at most a year |
| CoreScope account, settings, claims and devices | Until you delete it. Devices stay signed in for 30 days of not being used |
| CoreScope sign-in records | 90 days |
| CoreScope record of emails sent to you, with the address | 90 days, also after you delete the account |
| CoreScope history of actions on your account | Kept; once the account is deleted it is linked only to an account number |
| ScotMesh Alerts account, watched nodes and every alert sent | Until you ask us to delete it; nothing is deleted automatically before then |
| Shared coverage plans | 7 days |
| Reach checker results | 7 days, including any already made when a node is removed |
| Copy of your data that we made for you, and the email address we sent it to | Deleted from our server 3 days after it is made |
| Record of a request for your data | 12 months |
| Wiki account and edits | While the wiki runs; edits stay in the public page history |
| Emails to contact@scotmesh.net | As long as needed to deal with them |

Backups: copies of the Stream and CoreScope account databases are kept for 7 days, so an account you delete stays in them for up to 7 days. Other server backups can hold data for longer than the live copy. Stream readers may keep their own copies, which we don't control.

## Your choices and rights

### Removing a node

If a node is yours, remove it at [stream.scotmesh.net](https://stream.scotmesh.net/#node). You prove it from the node itself, by sending a one-time name in an advert or signing a message with the radio, and it is removed automatically:

1. Within about a minute it is hidden from CoreScope, Beacon and the Stream feed, and deleted from the Stream web API.
2. Its stored data is deleted at 04:00 UK time at least 7 days later. Until then you can undo the removal and nothing is lost.
3. We keep only its public key, so it stays filtered out if your radio is heard again. A new key, for example after a reset, is a new node and needs removing again.

You get a removal ID, and can ask for an emailed confirmation and a receipt when the data is deleted; your email address is deleted after the receipt. If you want the public key removed too, email us with the removal ID; without it we can't guarantee the node won't reappear when it is heard.

For a lost, broken, sold or stolen node, email us and we will remove it by hand.

Packets that other nodes send can still pass through your node after it is removed. Their routes name each repeater only by a short code of one to three bytes, which we can't filter out without altering everyone's packets. Once your node is removed we hold no record that links that code to it, so it is shown as an unknown hop.

### Removing an observer

Follow the steps at [stream.scotmesh.net](https://stream.scotmesh.net/#observer) to switch off its reporting. Once it has sent nothing for an hour, we hide it.

### Other ways to limit what we receive

- Turn off location sharing, or set a position away from your home.
- Use a node name that doesn't identify you.
- Use direct messages or a private channel for anything you don't want public.

### Your rights under UK data protection law

You can ask us to give you a copy of your data, correct it, delete it, restrict how we use it, or transfer data you gave us for an account. You can object at any time to our use of your data on the basis of legitimate interests; we will stop unless we have compelling reasons to continue, and will tell you what they are.

We usually can't tell who sent traffic other than adverts: most of it is encrypted, and anyone can choose any nickname on a public channel. So we can't normally find messages by sender. If a specific public message contains your personal details, send us its channel, time and text and we will look into removing it.

We can't delete copies held by other people, including Stream readers.

### Getting a copy of your data

Email **[contact@scotmesh.net](mailto:contact@scotmesh.net)** and tell us what to search:

- your ScotMesh account number, shown on your account page at login.scotmesh.net;
- the public key of each radio that is yours (you can have more than one);
- any other email address, Discord account or username you have used with us.

We check it's you first: from each radio, by a one-time name in an advert or a signed message; for an account, by a reply from its email address. We then send you one PDF covering every service, with the data attached as a file you can reuse. We email you a private link to it, which only opens with a one-time code sent to the same address, so only you can download it. Your copy, and the address we sent it to, are deleted from our server 3 days after it is made.

On Beacon and CoreScope you can also delete your account yourself, and CoreScope has a “Download my data” button under “My account”.

### Making a request or complaint

Email **[contact@scotmesh.net](mailto:contact@scotmesh.net)**, with the node name and public key if it's about a radio. We may ask you to show that you control it. We will reply within one month, and it's free in most cases.

To complain about how we've handled your data, email the same address; we will acknowledge it within 30 days and tell you the outcome. You can also complain to the UK regulator, the [Information Commissioner's Office](https://ico.org.uk/make-a-complaint/).

## Security, children and changes

Connections to our websites and MQTT servers are encrypted, and every MQTT login is checked. Passwords are stored only as hashes. Only the people who run the servers can reach them. No system is perfectly secure: if a breach puts you at high risk, we will tell you where we can.

Our services are not aimed at children. ScotMesh accounts, and accounts on Stream, Beacon, CoreScope and ScotMesh Alerts, are for people aged 13 or over.

We will update this policy when our services change, and announce significant changes on the ScotMesh Discord. The date at the top shows when it last changed.

For any question or request, email **[contact@scotmesh.net](mailto:contact@scotmesh.net)**.
