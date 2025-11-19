class TaskNode:
    def __init__(self, task_name, duration, priority):
        self.task_name = task_name
        self.duration = duration
        self.priority = priority
        self.next = None
#dus dit is wat node bevat voor linked list en altijd next= None

import csv

class TaskLinkedList:
    def __init__(self):
        self.head = None #dus gaan eigenlijk door hele lijst lopen altijd via head

    def add_task(self, task_name, duration, priority):
        new_node = TaskNode(task_name, duration, priority)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next: #dus gaat eigenlijk door tot laatste w/ is geen next meer
            current = current.next
        current.next = new_node #voegt deze aan laatste toe

    def remove_task(self, task_name):
        if self.head is None:
            return False
        # Wanneer eerste element verwijderd moet worden
        if self.head.task_name == task_name:
            self.head = self.head.next
            return True
        current = self.head
        while current.next: #dus door steeds current updaten naar current.next loopt zo hele lijst door tot einde w/ dan current next = None
            if current.next.task_name == task_name:
                current.next = current.next.next
                return True
            current = current.next
        return False

    def display_tasks(self):
        current = self.head
        while current: #als niet op head beginnen zoals vorige w/ daar apart gedaan dan current.next en anders current
            print(f"{current.task_name} | Duration: {current.duration} | Priority: {current.priority}")
            current = current.next

    def find_task(self, task_name):
        current = self.head
        while current:
            if current.task_name == task_name:
                return {
                    "task_name": current.task_name,
                    "duration": current.duration,
                    "priority": current.priority
                }
            current = current.next
        return None
#Neem het veld "duration" van dit TaskNode object.

    def calculate_total_duration(self):
        total = 0
        current = self.head
        while current:
            total += current.duration
            current = current.next
        return total

    def read_tasks_from_csv(self, file_path):
        with open(file_path, newline="") as f:
            reader = csv.reader(f)
            next(reader)  # skip header

            for task_name, duration, priority in reader:
                self.add_task(task_name, int(duration), int(priority)) #dus als tekst bestand vergeet nt nr float/int omzetten!

    def sorted_insert_by_priority(self, head, node):
        if head is None or node.priority < head.priority:
            node.next = head
            return node
        current = head
        while current.next and current.next.priority <= node.priority:
            current = current.next
        node.next = current.next #dus eerst die current.next dus op plaats v/ current komen nr volg zetten
        current.next = node #en dan dus moet voor die current.next dus w node
        return head #altijd dit w/ kan veranderen
#dus head is begin v/ nieuwe lijst en node moet w ingevoegd

    def sorted_insert_by_priority_duration(self, head, node):
        if (head is None or
            node.priority < head.priority or
            (node.priority == head.priority and node.duration < head.duration)):
            node.next = head
            return node
        current = head
        while current.next and (
            current.next.priority < node.priority or
            (current.next.priority == node.priority and current.next.duration <= node.duration)):
            current = current.next #dus blijven aflopen
        node.next = current.next #totdat dus waar is en dan dit doen
        current.next = node
        return head

    def reorder_tasks_by_priority(self):
        new_head = None #dus gaat in nieuwe lijst alles sorteren
        current = self.head
        while current:
            next_node = current.next #zodat als we current.next verand. niet dit kwijt raken
            current.next = None #doe dit gwn voor zekerheid zodat geen zaken overschrijft
            new_head = self.sorted_insert_by_priority(new_head, current) #dus current invoegen in nieuwe lijst
            current = next_node #zetten current op oude current.next en lopen dus zo verder in lus
        self.head = new_head

    def reorder_tasks_by_priority_duration(self):
        new_head = None
        current = self.head
        while current:
            next_node = current.next
            current.next = None
            new_head = self.sorted_insert_by_priority_duration(new_head, current)
            current = next_node
        self.head = new_head
#analoog vorige
