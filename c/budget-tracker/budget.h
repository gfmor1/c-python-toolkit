#ifndef BUDGET_H
#define BUDGET_H

typedef struct{
int id;
char date[11];
char type[10];
char category[15];
char description[100];
double amount;

} Entry;

void displayAllEntries(Entry *entries,int count);
void expenseDistribution(Entry *entries,int count);
void AddIncome(Entry **entries,int *count);
void modifyEntry(Entry *entries,int count);
void filterbyMonth(Entry *entries, int count);


#endif