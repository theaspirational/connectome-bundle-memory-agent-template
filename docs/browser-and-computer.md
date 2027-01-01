# The browser and Computer Use

Two connectors let the agent work where you work: **Browser** in web pages, and **Computer Use** in the windows of programs on your screen. Both are off until you tick them in the installer, for a new agent and for one that you have. To turn one on or off later, run the install command again.

What a page or a window says can try to talk the agent into something, and a model cannot be relied on to see through that every time. So what the two may do does not hang on the agent: the limits below are kept by the connectors themselves. They are limits, not a guarantee. Read [what is not protected](#what-is-not-protected) before you turn one on.

## Browser

The installer asks which browser the agent uses:

| Answer | What it means |
| --- | --- |
| A separate Chromium | Downloaded now, about 210 MB, from Google's Chrome for Testing. It is the agent's alone, and your own browser stays out of it. The usual answer |
| Your Google Chrome, with a profile of the agent's own | Nothing is downloaded. The agent starts a Chrome of its own beside yours, signed in nowhere |
| Your Google Chrome in your own profile | The agent works in the Chrome that you use, with everything that you are signed in to. Chrome needs the [Playwright Extension](https://chromewebstore.google.com/detail/playwright-extension/mmlmfjhmonkocbjadbfplnigmagldckm) by Microsoft for it, and asks you each time the agent connects |

With the first two answers the profile is kept in the agent's folder, in `conversation/browser`. Where you sign in there, in the agent's window, the agent is signed in too, until you sign out. Without a screen, as on a server, the browser runs unseen.

What the connector sees to:

- **This computer and the network it is in are not opened**: no page of a program on this computer, of a device beside it, or at a private address of your router or your company, also not when a page asks for it or sends the agent there. This holds for the first two answers.
- **Only web pages.** No files of this computer, no settings of the browser, and no tool that runs code in a page.
- **Files go through one folder.** What the agent downloads goes to `conversation/files/browser`, and it can give a page only what is in `conversation/files`.
- **In your own profile it asks you about each new site**, in a window on your screen that names the site. The agent cannot answer it. You can allow a site for an hour or for good, and no answer is a no. A yes is for that host and that port, not for others of the same company, and not for the same one without encryption. After three noes it asks nothing for ten minutes.
- **The browser's own sandbox stays on.**

## Computer Use

It works with [CuaDriver](https://github.com/trycua/cua), an open-source program that the installer downloads (about 60 MB on a Mac, 27 MB on Ubuntu). It needs a screen, and macOS 14 or newer.

- **It asks you about each program first**, in a window on your screen. You can allow a program for an hour or for good. Without your yes the agent sees only the names of the programs.
- **CuaDriver itself refuses every other window**, and the clipboard, the whole screen and ending programs, whatever the agent asks of it.
- **Some programs are never opened to it**: the terminals, system settings, password managers and installers that it knows. The list cannot have every program there is, so look at the name in the window before you allow one.
- **Questions of macOS for a permission or a password are yours.** CuaDriver gives them no input.

On a Mac, macOS asks for two permissions for CuaDriver when the agent uses it for the first time: Accessibility, and Screen & System Audio Recording. A window called "Set up Cua Driver" leads you through them, and without them it can do nothing. At the first picture of a window macOS asks once more, whether Cua Driver may "bypass the system private window picker": that is the same right to see the screen, so choose Allow. macOS repeats that question from time to time. On Ubuntu it works best in an Xorg session. Under Wayland it can see and use less.

What you allowed for good is in `conversation/computer/apps.json` and, for sites, in `conversation/browser/sites.json`. Delete a line, or the file, to be asked again. On Ubuntu a yes is for a program together with its file, so a program that an update moves is asked about anew.

## What is not protected

- **With Shell, Child agents or "Its own settings and connectors" on, all of this can be got around.** With any of them the agent can start programs with everything your account can do. The limits here keep a page or a window from steering the browser and the mouse. They do not lock up an agent that has a command line.
- **The agent can still be talked into something within its limits**: into sending a form on a site where it is signed in, or into telling a page something that it knows from your conversation. What it reads is marked as coming from outside, and a model can miss that.
- **Your router may answer at your connection's public address too**, from inside your home. The browser cannot tell that address from others on the internet.
- **In your own profile a site that you allow is allowed whole.** The agent can do there what you can, also write, buy and delete. Parts of other sites that are built into a page are seen with it and not asked about one by one. A site that sends the browser on to another one makes your Chrome call that other one, and only what comes back is kept from the agent. And there pages of your home network can be opened when you allow them.
- **A browser, a file manager or a code editor that you allow in Computer Use opens much more than one program.** The window that asks says so.
- **The Playwright Extension comes from the Chrome Web Store**, which updates it by itself. Everything else is pinned to one version and checked by its SHA-256.

For an agent that reads much of what strangers write, take the ticks at Shell, Child agents and "Its own settings and connectors" away, or give it an account of its own on the computer.
