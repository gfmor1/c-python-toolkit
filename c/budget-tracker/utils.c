#include "utils.h"

#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <ctype.h>

void clear_screen(void) {
    /* ANSI escape sequence (works on most terminals). */
    fputs("\033[2J\033[H", stdout);
    fflush(stdout);
}

void wait_for_enter(void) {
    char tmp[8];
    printf("\nPress Enter to continue...");
    fflush(stdout);
    /* Read a whole line to avoid leftover newline issues. */
    fgets(tmp, sizeof(tmp), stdin);
}

static void trim_newline(char *s) {
    if (!s) return;
    s[strcspn(s, "\n")] = '\0';
}

int read_line(const char *prompt, char *buf, size_t buf_size) {
    if (prompt) {
        fputs(prompt, stdout);
        fflush(stdout);
    }
    if (!fgets(buf, (int)buf_size, stdin)) {
        return 0;
    }
    trim_newline(buf);
    return 1;
}

static int parse_int_strict(const char *s, int *out) {
    char *end = NULL;
    long v;

    if (!s) return 0;

    while (*s && isspace((unsigned char)*s)) s++;

    if (*s == '\0') return 0;

    v = strtol(s, &end, 10);
    if (end == s) return 0;

    while (*end && isspace((unsigned char)*end)) end++;
    if (*end != '\0') return 0;

    if (v < -2147483648L || v > 2147483647L) return 0;

    *out = (int)v;
    return 1;
}

int read_int(const char *prompt, int *out) {
    char line[128];
    if (!read_line(prompt, line, sizeof(line))) return 0;
    return parse_int_strict(line, out);
}

int read_int_range(const char *prompt, int min, int max, int *out) {
    int v;
    while (1) {
        if (!read_int(prompt, &v)) return 0;
        if (v >= min && v <= max) {
            *out = v;
            return 1;
        }
        printf("Please enter a number between %d and %d.\n", min, max);
    }
}

int parse_money(const char *s, double *out) {
    char *end = NULL;
    double v;

    if (!s) return 0;

    while (*s && isspace((unsigned char)*s)) s++;
    if (*s == '$') s++;
    while (*s && isspace((unsigned char)*s)) s++;

    if (*s == '\0') return 0;

    v = strtod(s, &end);
    if (end == s) return 0;

    while (*end && isspace((unsigned char)*end)) end++;
    if (*end != '\0') return 0;

    *out = v;
    return 1;
}

int is_valid_date_yyyy_mm_dd(const char *s) {
    /* Basic validation: YYYY-MM-DD with digits and hyphens in the right places. */
    if (!s) return 0;
    if (strlen(s) != 10) return 0;

    for (int i = 0; i < 10; i++) {
        if (i == 4 || i == 7) {
            if (s[i] != '-') return 0;
        } else {
            if (!isdigit((unsigned char)s[i])) return 0;
        }
    }
    return 1;
}

int equals_ignore_case(const char *a, const char *b) {
    if (!a || !b) return 0;
    while (*a && *b) {
        if (tolower((unsigned char)*a) != tolower((unsigned char)*b)) return 0;
        a++;
        b++;
    }
    return *a == '\0' && *b == '\0';
}
