#ifndef UTILS_H
#define UTILS_H

#include <stddef.h>

/* Clears the terminal screen (best-effort). */
void clear_screen(void);

/* Prompts the user and waits for Enter. */
void wait_for_enter(void);

/* Reads a line from stdin into buf (newline trimmed). Returns 1 on success, 0 on EOF. */
int read_line(const char *prompt, char *buf, size_t buf_size);

/* Reads an int from stdin. Returns 1 on success, 0 on EOF/invalid. */
int read_int(const char *prompt, int *out);

/* Reads an int and enforces [min, max]. Returns 1 on success, 0 on EOF. */
int read_int_range(const char *prompt, int min, int max, int *out);

/* Parses money-like strings: optional whitespace, optional '$', then number. Returns 1 on success. */
int parse_money(const char *s, double *out);

/* Validates "YYYY-MM-DD" format (basic structural validation). */
int is_valid_date_yyyy_mm_dd(const char *s);

/* Case-insensitive equality. Returns 1 if equal. */
int equals_ignore_case(const char *a, const char *b);

#endif
