CC ?= gcc
CFLAGS ?= -Wall -Wextra -Wpedantic -std=c11 -O2

TARGET := budget_tracker
SRCS := main.c budget.c data.c ordering.c utils.c
OBJS := $(SRCS:.c=.o)

.PHONY: all clean run format

all: $(TARGET)

$(TARGET): $(OBJS)
	$(CC) $(CFLAGS) -o $@ $^

%.o: %.c
	$(CC) $(CFLAGS) -c $< -o $@

run: all
	./$(TARGET)

clean:
	rm -f $(TARGET) $(OBJS)
