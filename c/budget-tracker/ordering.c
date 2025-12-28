#include "ordering.h"

#include <stdlib.h>
#include <string.h>

static int cmp_int(int a, int b) {
    return (a > b) - (a < b);
}

int compareByID(const void *a, const void *b) {
    const Entry *ea = (const Entry *)a;
    const Entry *eb = (const Entry *)b;
    return cmp_int(ea->id, eb->id);
}

int compareByDate(const void *a, const void *b) {
    const Entry *ea = (const Entry *)a;
    const Entry *eb = (const Entry *)b;
    return strcmp(ea->date, eb->date);
}

int compareByAmount(const void *a, const void *b) {
    const Entry *ea = (const Entry *)a;
    const Entry *eb = (const Entry *)b;
    double diff = ea->amount - eb->amount;
    return (diff > 0) - (diff < 0);
}

int compareByDescription(const void *a, const void *b) {
    const Entry *ea = (const Entry *)a;
    const Entry *eb = (const Entry *)b;
    return strcmp(ea->description, eb->description);
}

void sortbyID(Entry *entries, int count) {
    qsort(entries, (size_t)count, sizeof(Entry), compareByID);
}

void sortByDate(Entry *entries, int count) {
    qsort(entries, (size_t)count, sizeof(Entry), compareByDate);
}

void sortByAmount(Entry *entries, int count) {
    qsort(entries, (size_t)count, sizeof(Entry), compareByAmount);
}

void sortByDescription(Entry *entries, int count) {
    qsort(entries, (size_t)count, sizeof(Entry), compareByDescription);
}
