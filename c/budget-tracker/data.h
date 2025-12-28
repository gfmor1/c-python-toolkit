#ifndef DATA_H
#define DATA_H

#include "budget.h"

int readFromFile(const char *filename,Entry **entries);
void writeAllEntries(const char *filename, Entry *entries, int count);

#endif