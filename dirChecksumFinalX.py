########################################################
#
# imported all required labrary
#
########################################################
import sys
import os
import hashlib
import schedule
import time
##########################################################
#
#   Function name :     Calcutale Checkusm 
#   Input :             FileName
#   Description :       Read all the Data from files
#   Date :              20/07/2026   
#   Author :            Sarthak Mahendar Lunawat
#
##########################################################

# Function to calculate checksum
def CalculateChecksum(FileName):

    fobj = open(FileName, "rb")

    hobj = hashlib.md5()

    Buffer = fobj.read(1024)

    while len(Buffer) > 0:
        hobj.update(Buffer)
        Buffer = fobj.read(1024)

    fobj.close()

    return hobj.hexdigest()
######################################################################
#
#   Function name :     FindDuplicate 
#   Input :             DirectoryName)
#   Description :       Find all the Duplicate file in terms of "Data"
#   Date :              20/07/2026   
#   Author :            Sarthak Mahendar Lunawat
#
####################################################################
# Function to find duplicate files
def FindDuplicate(DirectoryName):

    if not os.path.exists(DirectoryName):
        print("Path is invalid")
        return {}

    if not os.path.isdir(DirectoryName):
        print("It is not a directory")
        return {}

    Duplicate = {}

    for FolderName, Subfolder, FileName in os.walk(DirectoryName):

        for fname in FileName:

            fname = os.path.join(FolderName, fname)

            Checksum = CalculateChecksum(fname)

            if Checksum in Duplicate:
                Duplicate[Checksum].append(fname)
            else:
                Duplicate[Checksum] = [fname]

    return Duplicate
#########################################################
#
#   Function name :     DeleteDuplicate 
#   Input :             DirectoryName
#   Description :       Delete all the Duplicate file 
#   Date :              20/07/2026   
#   Author :            Sarthak Mahendar Lunawat
#
#########################################################

# Function to delete duplicate files and create log
def DeleteDuplicate(DirectoryName):

    MyDict = FindDuplicate(DirectoryName)

    timestamp = time.strftime("%Y-%m-%d_%H-%M-%S")
    LogFile = os.path.join(DirectoryName, "Marvelous_%slog"% timestamp)

    fobj = open("LogFile", "w")

    fobj.write("*" * 50 + "\n")
    fobj.write("Duplicate File Log\n")
    fobj.write("Created : %s\n" % time.ctime())
    fobj.write("*" * 50 + "\n\n")

    Result = list(filter(lambda X: len(X) > 1, MyDict.values()))

    Count = 0
    TotalDeleted = 0

    for value in Result:

        fobj.write("Original File : %s\n" % value[0])

        for subvalue in value:
            Count += 1

            if Count > 1:
                os.remove(subvalue)
                TotalDeleted += 1

                print("Deleted :", subvalue)
                fobj.write("Deleted : %s\n" % subvalue)

        Count = 0
        fobj.write("\n")

    fobj.write("Total Deleted Files : %d\n" % TotalDeleted)
    fobj.write("Completed : %s\n" % time.ctime())

    fobj.close()

    print("Log file created :", LogFile)
    print("Total Deleted Files :", TotalDeleted)
##########################################################
#
#   Function name :     main
#   Input :             Command line arguments
#   Description :       It controls the script
#   Date :              20/07/2026   
#   Author :            Sarthak lunawat 
#
##########################################################

def main():

    if len(sys.argv) != 3:
        print("Usage : python Program.py <TimeInSeconds> <DirectoryName>")
        return

    TimeInterval = int(sys.argv[1])
    DirectoryName = sys.argv[2]

    # Run immediately
    DeleteDuplicate(DirectoryName)

    # Schedule every N seconds
    schedule.every(TimeInterval).seconds.do(DeleteDuplicate, DirectoryName)

    while True:
        schedule.run_pending()
        time.sleep(1)
##########################################################
#
#   Starter of the automation script
#
##########################################################

if __name__ == "__main__":
    main()