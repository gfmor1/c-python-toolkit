#include "data.h"

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <errno.h>

static void copy_field(char *dst, size_t dst_size, const char *src) {
    if (!dst || dst_size == 0) return;
    if (!src) {
        dst[0] = '\0';
        return;
    }
    snprintf(dst, dst_size, "%s", src);
}

int readFromFile(const char *filename, Entry **entries) {
    FILE *file = fopen(filename, "r");
    if (!file) {
        /* Not fatal: start with an empty list. */
        *entries = NULL;
        return 0;
    }

    size_t capacity = 16;
    int count = 0;
    char line[512];

    *entries = (Entry *)malloc(capacity * sizeof(Entry));
    if (!*entries) {
        fprintf(stderr, "Error: memory allocation failed while reading '%s'.\n", filename);
        fclose(file);
        return -1;
    }

    while (fgets(line, sizeof(line), file)) {
        /* Skip blank lines. */
        if (line[0] == '\n' || line[0] == '\0') continue;

        if ((size_t)count >= capacity) {
            capacity *= 2;
            Entry *tmp = (Entry *)realloc(*entries, capacity * sizeof(Entry));
            if (!tmp) {
                fprintf(stderr, "Error: memory reallocation failed while reading '%s'.\n", filename);
                free(*entries);
                *entries = NULL;
                fclose(file);
                return -1;
            }
            *entries = tmp;
        }

        Entry e;
        memset(&e, 0, sizeof(e));

        /* Format: id|date|type|category|description|amount */
        char *token = strtok(line, "|");
        if (!token) continue;

        char *end = NULL;
        long id = strtol(token, &end, 10);
        if (end == token) continue;
        e.id = (int)id;

        token = strtok(NULL, "|");
        if (!token) continue;
        copy_field(e.date, sizeof(e.date), token);
        e.date[strcspn(e.date, "\n")] = '\0';

        token = strtok(NULL, "|");
        if (!token) continue;
        copy_field(e.type, sizeof(e.type), token);
        e.type[strcspn(e.type, "\n")] = '\0';

        token = strtok(NULL, "|");
        if (!token) continue;
        copy_field(e.category, sizeof(e.category), token);
        e.category[strcspn(e.category, "\n")] = '\0';

        token = strtok(NULL, "|");
        if (!token) continue;
        copy_field(e.description, sizeof(e.description), token);
        e.description[strcspn(e.description, "\n")] = '\0';

        token = strtok(NULL, "\n");
        if (!token) continue;

        errno = 0;
        double amt = strtod(token, &end);
        if (end == token || errno != 0) continue;
        e.amount = amt;

        (*entries)[count++] = e;
    }

    fclose(file);

    if (count == 0) {
        free(*entries);
        *entries = NULL;
    }

    return count;
}

void writeAllEntries(const char *filename, Entry *entries, int count) {
    FILE *fp = fopen(filename, "w");
    if (!fp) {
        perror("Failed to open file for writing");
        return;
    }

    for (int i = 0; i < count; i++) {
        const Entry *e = &entries[i];
        fprintf(fp, "%d|%s|%s|%s|%s|%.2f\n",
                e->id,
                e->date,
                e->type,
                e->category,
                e->description,
                e->amount);
    }

    fclose(fp);
}
