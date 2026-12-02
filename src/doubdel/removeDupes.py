#!/usr/bin/python

import os
import shutil

from doubdel.modules.Hashing import GetFileHash
from doubdel.modules.Parser import GetArguments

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
    RemoveDuplicates(sourceDirectory, destinationDirectory, fileList, arguments.r)

def ValidDirectory(dir):
    valid = True

    if (not os.path.exists(dir)):
        print(f"Directory {dir} not found!")
        valid = False
    elif (os.path.isfile(dir)):
        print("Not a directory!")
        valid = False

    return valid


def RemoveDuplicates(source, dest, files, recurse, hashList = []):
    print(files)
    duplicateNumber = 1
    for file in files:

        filePath = source + "/" + file
        if (os.path.isdir(filePath)):
            if (recurse):
                RemoveDuplicates(filePath, dest, os.listdir(filePath), recurse, hashList)
                continue
            else:
                print(f"{filePath} is a directory and -r not specified, skipping")
                continue
        
        hsh = GetFileHash(filePath)
        
        if hsh in hashList:
            print(f"{file} is a duplicate with hash {hsh}")
            if (dest == ""):
                os.remove(filePath)
            else:
                movePath = dest
                if (os.path.exists(dest + "/" + file)):
                    movePath = movePath + "/" + f"{file}_{duplicateNumber}"
                    duplicateNumber += 1
                shutil.move(filePath, movePath)
        else:
            hashList.append(hsh)