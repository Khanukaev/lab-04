import unittest

from src.algorithms.queue import Queue


class TestQueue(unittest.TestCase):
    def test_queue(self):
        queue = Queue()

        self.assertFalse(bool(queue))

        queue.put(10)
        queue.put(20)

        self.assertEqual(len(queue), 2)
        self.assertTrue(bool(queue))
        self.assertEqual(queue.get_item(), 10)
        self.assertEqual(len(queue), 2)
        self.assertEqual(queue.del_item(), 10)
        self.assertEqual(queue.del_item(), 20)
        self.assertEqual(len(queue), 0)
        self.assertFalse(bool(queue))

    def test_empty_queue(self):
        queue = Queue()

        with self.assertRaises(IndexError):
            queue.del_item()

        with self.assertRaises(IndexError):
            queue.get_item()
