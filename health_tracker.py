{
  "metadata": {
    "kernelspec": {
      "name": "python",
      "display_name": "Python (Pyodide)",
      "language": "python"
    },
    "language_info": {
      "codemirror_mode": {
        "name": "python",
        "version": 3
      },
      "file_extension": ".py",
      "mimetype": "text/x-python",
      "name": "python",
      "nbconvert_exporter": "python",
      "pygments_lexer": "ipython3",
      "version": "3.8"
    }
  },
  "nbformat_minor": 5,
  "nbformat": 4,
  "cells": [
    {
      "id": "3ba70e72-3251-4f0d-8737-1af3acf5a84a",
      "cell_type": "code",
      "source": "class HealthMetricLog:\n    \"\"\"Store and summarize entries for a health metric.\"\"\"\n\n    def __init__(self, name, goal, initial_capacity=4):\n        \"\"\"Create an empty log with the given name, goal, and capacity.\"\"\"\n        if isinstance(initial_capacity, bool) or not isinstance(initial_capacity, int):\n            raise TypeError(\"Initial capacity must be an integer.\")\n        if initial_capacity <= 0:\n            raise ValueError(\"Initial capacity must be positive.\")\n        if isinstance(goal, bool) or not isinstance(goal, (int, float)):\n            raise TypeError(\"Goal must be a number.\")\n        if goal <= 0:\n            raise ValueError(\"Goal must be positive.\")\n\n        self._name = name\n        self._goal = goal\n        self._initial_capacity = initial_capacity\n        self._capacity = initial_capacity\n        self._size = 0\n        self._storage = [None] * initial_capacity\n\n    def add(self, value):\n        \"\"\"Add a positive number to the log, resizing if it is full.\"\"\"\n        if isinstance(value, bool) or not isinstance(value, (int, float)):\n            raise TypeError(\"Entry must be an integer or float.\")\n        if value <= 0:\n            raise ValueError(\"Entry must be positive.\")\n\n        if self._size == self._capacity:\n            self._resize(self._capacity * 2)\n\n        self._storage[self._size] = value\n        self._size += 1\n\n    def get(self, index):\n        \"\"\"Return the entry at a valid logical index.\"\"\"\n        if not isinstance(index, int) or isinstance(index, bool):\n            raise IndexError(\"Index out of range.\")\n        if index < 0 or index >= self._size:\n            raise IndexError(\"Index out of range.\")\n\n        return self._storage[index]\n\n    def total(self):\n        \"\"\"Return the sum of all entries in the log.\"\"\"\n        result = 0\n        for index in range(self._size):\n            result += self._storage[index]\n        return result\n\n    def average(self):\n        \"\"\"Return the average entry, or zero if the log is empty.\"\"\"\n        if self._size == 0:\n            return 0\n        return self.total() / self._size\n\n    def clear(self):\n        \"\"\"Remove all entries and restore the initial capacity.\"\"\"\n        self._capacity = self._initial_capacity\n        self._size = 0\n        self._storage = [None] * self._initial_capacity\n\n    def __len__(self):\n        \"\"\"Return the number of entries in the log.\"\"\"\n        return self._size\n\n    def capacity(self):\n        \"\"\"Return the current physical storage capacity.\"\"\"\n        return self._capacity\n\n    def _resize(self, new_capacity):\n        \"\"\"Replace storage with a larger list and copy existing entries.\"\"\"\n        new_storage = [None] * new_capacity\n        for index in range(self._size):\n            new_storage[index] = self._storage[index]\n\n        self._storage = new_storage\n        self._capacity = new_capacity",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": 1
    },
    {
      "id": "27af558c-b1ab-4380-a455-b188b5a75393",
      "cell_type": "code",
      "source": "",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": null
    }
  ]
}