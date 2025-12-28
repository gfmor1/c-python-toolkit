#ifndef ORDERING_H
#define ORDERING_H

#include "budget.h"

int compareByID(const void *a,const void *b);
int compareByDate(const void *a,const void *b);
int compareByAmount(const void *a, const void *b); 
int compareByDescription(const void *a, const void *b); 

void sortbyID(Entry *entries, int count);
void sortByDate(Entry *entries,int count);
void sortByAmount(Entry *entries,int count);
void sortByDescription(Entry *entries,int count);


#endif