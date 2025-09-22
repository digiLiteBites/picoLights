# Overview

Drive a string of RGBW Addressble LEDs from an RPi Pico2 W

Connects to WiFi AP and hosts a basic webapp for control.

# Debugging

The rpi can mount the load FS to allow it to run locally edited files:

    mpremote mount python repl --inject-file python/main.py 

used ctrl+k to start, 

ctrl+c to kill, ctrl+d to remount refreshing changed files.


# Copying to the rpi pico

    mpremote cp -r python/* static :/

This allows it to run standalone
