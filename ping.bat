@echo off
rem is it the router or the internet?
ping -n 4 192.168.1.1
ping -n 4 8.8.8.8
pause
