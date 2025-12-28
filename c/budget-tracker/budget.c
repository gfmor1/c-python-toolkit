#include "budget.h"

#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <time.h>

#include "data.h"
#include "utils.h"

static void print_entries_header(void) {
    printf("%-4s %-12s %-8s %-10s %-15s %s\n",
           "ID", "Date", "Type", "Category", "Description", "Amount");
    printf("------------------------------------------------------------\n");
}

void displayAllEntries(Entry *entries, int count) {
    printf("\nFinances Summary\n");
    printf("=================\n");
    print_entries_header();

    for (int i = 0; i < count; i++) {
        printf("%-4d %-12s %-8s %-10s %-15s $%.2f\n",
               entries[i].id,
               entries[i].date,
               entries[i].type,
               entries[i].category,
               entries[i].description,
               entries[i].amount);
    }
}

void expenseDistribution(Entry *entries, int count) {
    double totalIncome = 0.0;
    double totalExpenses = 0.0;
    double needs = 0.0;
    double wants = 0.0;

    for (int i = 0; i < count; i++) {
        if (equals_ignore_case(entries[i].type, "income")) {
            totalIncome += entries[i].amount;
        } else if (equals_ignore_case(entries[i].type, "expense")) {
            totalExpenses += entries[i].amount;

            /* Needs/Wants classification only makes sense on expenses. */
            if (equals_ignore_case(entries[i].category, "Needs")) needs += entries[i].amount;
            if (equals_ignore_case(entries[i].category, "Wants")) wants += entries[i].amount;
        }
    }

    double netBalance = totalIncome - totalExpenses;

    double needsPercentExp = (totalExpenses > 0) ? (needs / totalExpenses) * 100 : 0;
    double wantsPercentExp = (totalExpenses > 0) ? (wants / totalExpenses) * 100 : 0;
    double needsPercentInc = (totalIncome > 0) ? (needs / totalIncome) * 100 : 0;
    double wantsPercentInc = (totalIncome > 0) ? (wants / totalIncome) * 100 : 0;

    printf("\n==== Expense Distribution Report ====\n");
    printf("Total Income:   $%.2f\n", totalIncome);
    printf("Total Expenses: $%.2f\n", totalExpenses);
    printf("Needs: $%.2f (%.2f%% of expenses, %.2f%% of income)\n",
           needs, needsPercentExp, needsPercentInc);
    printf("Wants: $%.2f (%.2f%% of expenses, %.2f%% of income)\n",
           wants, wantsPercentExp, wantsPercentInc);
    printf("Net Balance:    $%.2f\n", netBalance);
    printf("====================================\n");
}

static void safe_copy(char *dst, size_t dst_size, const char *src) {
    if (!dst || dst_size == 0) return;
    if (!src) {
        dst[0] = '\0';
        return;
    }

    /* Copy with truncation, always NUL-terminate. */
    size_t n = strlen(src);
    if (n >= dst_size) n = dst_size - 1;
    memcpy(dst, src, n);
    dst[n] = '\0';
}

void AddIncome(Entry **entries, int *count) {
    Entry newE;
    memset(&newE, 0, sizeof(newE));

    int maxID = 99;
    for (int i = 0; i < *count; i++) {
        if ((*entries)[i].id > maxID) maxID = (*entries)[i].id;
    }
    newE.id = maxID + 1;

    char line[256];

    /* Date */
    if (!read_line("Use today's date? (y/n): ", line, sizeof(line))) return;
    if (line[0] == 'y' || line[0] == 'Y') {
        time_t t = time(NULL);
        struct tm *tm_info = localtime(&t);
        strftime(newE.date, sizeof(newE.date), "%Y-%m-%d", tm_info);
    } else {
        while (1) {
            if (!read_line("Enter date (YYYY-MM-DD): ", line, sizeof(line))) return;
            if (is_valid_date_yyyy_mm_dd(line)) break;
            printf("Invalid date format. Use YYYY-MM-DD.\n");
        }
        safe_copy(newE.date, sizeof(newE.date), line);
    }

    /* Type */
    while (1) {
        if (!read_line("Type (income/expense): ", line, sizeof(line))) return;
        if (equals_ignore_case(line, "income") || equals_ignore_case(line, "expense")) break;
        printf("Invalid type. Please enter 'income' or 'expense'.\n");
    }
    safe_copy(newE.type, sizeof(newE.type), equals_ignore_case(line, "income") ? "income" : "expense");

    /* Category (free-form, but stored in fixed buffer) */
    if (!read_line("Category: ", line, sizeof(line))) return;
    safe_copy(newE.category, sizeof(newE.category), line);

    /* Description */
    if (!read_line("Description: ", line, sizeof(line))) return;
    safe_copy(newE.description, sizeof(newE.description), line);

    /* Amount */
    double amt;
    while (1) {
        if (!read_line("Amount (e.g., 12.50 or $12.50): ", line, sizeof(line))) return;
        if (parse_money(line, &amt)) break;
        printf("Invalid amount. Try again.\n");
    }
    newE.amount = amt;

    Entry *tmp = realloc(*entries, (size_t)(*count + 1) * sizeof(Entry));
    if (!tmp) {
        perror("Failed to allocate memory for new entry");
        return;
    }
    *entries = tmp;
    (*entries)[*count] = newE;
    (*count)++;

    printf("Entry added successfully with ID: %d\n", newE.id);
    writeAllEntries("finances.txt", *entries, *count);
}

void modifyEntry(Entry *entries, int count) {
    int targetId;
    if (!read_int("Enter ID of entry to modify: ", &targetId)) return;

    for (int i = 0; i < count; i++) {
        if (entries[i].id != targetId) continue;

        printf("\nCurrent Details:\n");
        printf("ID: %d\n", entries[i].id);
        printf("Date: %s\n", entries[i].date);
        printf("Type: %s\n", entries[i].type);
        printf("Category: %s\n", entries[i].category);
        printf("Description: %s\n", entries[i].description);
        printf("Amount: $%.2f\n", entries[i].amount);

        int choice;
        if (!read_int_range("\nModify:\n1. Date\n2. Amount\nChoice: ", 1, 2, &choice)) return;

        char buffer[256];

        if (choice == 1) {
            while (1) {
                if (!read_line("Enter new Date (YYYY-MM-DD): ", buffer, sizeof(buffer))) return;
                if (is_valid_date_yyyy_mm_dd(buffer)) break;
                printf("Invalid date format. Use YYYY-MM-DD.\n");
            }
            safe_copy(entries[i].date, sizeof(entries[i].date), buffer);
        } else {
            double amt;
            while (1) {
                if (!read_line("Enter new Amount (e.g., 12.50 or $12.50): ", buffer, sizeof(buffer))) return;
                if (parse_money(buffer, &amt)) break;
                printf("Invalid amount. Try again.\n");
            }
            entries[i].amount = amt;
        }

        printf("Entry updated successfully.\n");
        writeAllEntries("finances.txt", entries, count);
        return;
    }

    printf("Entry with ID %d not found.\n", targetId);
}

void filterbyMonth(Entry *entries, int count) {
    int year, month;

    if (!read_int_range("Enter year (YYYY): ", 1900, 2100, &year)) return;
    if (!read_int_range("Enter month (1-12): ", 1, 12, &month)) return;

    char targetPrefix[8];
    snprintf(targetPrefix, sizeof(targetPrefix), "%04d-%02d", year, month);

    printf("\nEntries for %s:\n", targetPrefix);
    print_entries_header();

    int found = 0;
    for (int i = 0; i < count; i++) {
        if (strncmp(entries[i].date, targetPrefix, 7) == 0) {
            printf("%-4d %-12s %-8s %-10s %-15s $%.2f\n",
                   entries[i].id,
                   entries[i].date,
                   entries[i].type,
                   entries[i].category,
                   entries[i].description,
                   entries[i].amount);
            found = 1;
        }
    }

    if (!found) {
        printf("No entries found for %s.\n", targetPrefix);
    }
}
