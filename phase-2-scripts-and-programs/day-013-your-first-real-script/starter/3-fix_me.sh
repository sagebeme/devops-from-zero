#!/usr/bin/env bash
# Copy the file named by the first argument into the folder named by the second, then say so.
file=$1
folder=$2
cd $folder
cp $file .
echo "Copied `basename $file`"
