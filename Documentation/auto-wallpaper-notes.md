**To do**

- [ ] update set_wallpaper 

---

**Working with dates** 

| Code                                                 | Use                                                |
| ---------------------------------------------------- | -------------------------------------------------- |
| `datetime.date.today()`                              | returns today's date                               |
| `datetime.date.today() + datetime.timedelta(days=x)` | returns the date of x amount of days in the future |
| `datetime.datetime.now()`                            | returns the date AND time currently                |

---

**Running gsettings**

It is recommended to use `subprocess.run()` to pass commands. It is the standard way to run external programs or system commands directly in a Python script. 

`os.system()` is also able to pass commands except it does it by routing through a shell. This is less secure because it opens the script up to shell injection attacks if passing user input or dynamic variables. 

`subprocess.run()` is preferred because it runs the executable directly via system calls (`fork` and `exec` on Linux), this bypasses the need for the shell. 