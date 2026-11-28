import argparse

def CreateParser():

    decidingParser = argparse.ArgumentParser(add_help=False)
    decidingParser.add_argument('--delete', help="if specified, files are deleted as opposed to moved out of directory", required=False, action='store_true')
    decidingArgs, _ = decidingParser.parse_known_args()

    mainParser = argparse.ArgumentParser(
        parents=[decidingParser],
        prog="doubdel",
        description="Filters files that are the exact same out of a directory",
        epilog="Created by Finch H"
    )

    mainParser.add_argument('source', type=str, help="The source directory to look for duplicates in")

    if (not decidingArgs.delete):
        mainParser.add_argument('destination', type=str, help="The destination directory for duplicate files to be moved to")

    mainParser.add_argument('-r', help='Recurse through directorys', action='store_true')

    return mainParser


def GetArguments():
    return CreateParser().parse_args()
