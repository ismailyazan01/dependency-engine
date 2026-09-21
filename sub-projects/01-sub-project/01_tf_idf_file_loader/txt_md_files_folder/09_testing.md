# Checking a document loader

A small loader can be tested with a folder containing three known files.
Check that the program returns each intended filename exactly once.
Compare the loaded strings with the original file contents.
An empty file and a filename containing spaces can reveal assumptions in the code.
If the output looks wrong, reproduce the problem using the smallest collection that still demonstrates it.
