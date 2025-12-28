#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "budget.h"
#include "data.h"
#include "ordering.h"
#include "utils.h"

static void print_menu(void) {
    printf("Budget Tracking System\n");
    printf("=====================\n");
    printf("1. Display all entries\n");
    printf("2. Expense Distribution\n");
    printf("3. Sort Entries\n");
    printf("4. Add Income/Expense Entry\n");
    printf("5. Modify Entry\n");
    printf("6. Filter by Month\n");
    printf("7. Exit\n");
}

static void handle_sort(Entry *entries, int count) {
    int sortChoice;
    if (!read_int_range("Sort by:\n1. ID\n2. Date\n3. Amount\n4. Description\nChoice: ", 1, 4, &sortChoice)) return;

    const char *sortType = NULL;
    switch (sortChoice) {
        case 1: sortbyID(entries, count); sortType = "ID"; break;
        case 2: sortByDate(entries, count); sortType = "date"; break;
        case 3: sortByAmount(entries, count); sortType = "amount"; break;
        case 4: sortByDescription(entries, count); sortType = "description"; break;
        default: break;
    }

    if (sortType) {
        printf("Entries sorted by %s.\n", sortType);
        displayAllEntries(entries, count);
    }
}

int main(void) {
    Entry *entries = NULL;
    int count = readFromFile("finances.txt", &entries);
    if (count < 0) {
        fprintf(stderr, "Failed to load data from finances.txt\n");
        return 1;
    }

    clear_screen();

    int choice = 0;
    while (choice != 7) {
        print_menu();
        if (!read_int_range("Choice: ", 1, 7, &choice)) break;

        printf("\n");
        switch (choice) {
            case 1:
                displayAllEntries(entries, count);
                wait_for_enter();
                clear_screen();
                break;
            case 2:
                expenseDistribution(entries, count);
                wait_for_enter();
                clear_screen();
                break;
            case 3:
                handle_sort(entries, count);
                wait_for_enter();
                clear_screen();
                break;
            case 4:
                AddIncome(&entries, &count);
                wait_for_enter();
                clear_screen();
                break;
            case 5:
                modifyEntry(entries, count);
                wait_for_enter();
                clear_screen();
                break;
            case 6:
                filterbyMonth(entries, count);
                wait_for_enter();
                clear_screen();
                break;
            case 7:
                printf("Goodbye and thanks for using the budget tracker!\n");
                break;
            default:
                /* read_int_range guarantees range, so this shouldn't happen. */
                printf("Invalid choice.\n");
                break;
        }

        printf("\n");
    }

    free(entries);
    return 0;
}
