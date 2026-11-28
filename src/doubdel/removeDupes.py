#!/usr/bin/python

import os
import shutil

from .Hashing import GetFileHash
from .Parser import GetArguments

def Main():
    arguments = GetArguments()
    sourceDirectory = arguments.source
    destinationDirectory = ""
    if(not ValidDirectory(sourceDirectory)): return
    
    if (not arguments.delete):
        destinationDirectory = arguments.destination
        if (not ValidDirectory(destinationDirectory)): return
        destinationDirectory = os.path.abspath(destinationDirectory)

    sourceDirectory = os.path.abspath(sourceDirectory)
    fileList = os.listdir(sourceDirectory)

    RemoveDuplicates(sourceDirectory, destinationDirectory, fileList)

def ValidDirectory(dir):
    valid = True

    if (not os.path.exists(dir)):
        print(f"Directory {dir} not found!")
        valid = False
    elif (os.path.isfile(dir)):
        print("Not a directory!")
        valid = False

    return valid


def RemoveDuplicates(source, dest, files):
    hashList = []
    for file in files:
        filePath = source + "/" + file
        hsh = GetFileHash(filePath)
        
        if hsh in hashList:
            if (dest == ""):
                os.remove(filePath)
            else:
                shutil.move(filePath, dest)
        else:
            hashList.append(hsh)

Main()