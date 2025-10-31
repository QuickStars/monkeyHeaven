import time
import string
import random
import matplotlib.pyplot as plt


def generate_unique_id():
    timestamp = str(int(time.time() * 100))
    randomStr = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
    return timestamp + randomStr # generate a unique ID for each monkey

class Monkey:
    def __init__(self, category, reserve):
        self.reserve = reserve
        self.children = 0
        self.id = generate_unique_id()
        self.category = category
        self.status = 1  # alive = 1 dead = 0
        self.borrow_from = {}
        self.lend_to = {}
    def pick_banana(self):
        self.reserve -= 1 # climb tree consumes 1 banana
        var = random.random()
        if var < 0.25:
            banana = 1
        elif 0.25 < var < 0.75:
            banana = 2
        else:
            banana = 4
        self.reserve += banana
    def rotten_banana(self, rottenProb=0.1):  # each banana in reserve will have a certain prob of rotten each day
        if self.reserve > 0:
            reserve = self.reserve
            for _ in range(reserve):
                if random.random() < rottenProb:
                    self.reserve -= 1

    def borrow(self, lenderId, amount=1):
        self.borrow_from[lenderId] = amount
        self.reserve += amount

    def lend(self, borrowerId, amount=1):
        self.lend_to[borrowerId] = amount
        self.reserve -= amount

    def repay(self, lenderId, amount=1):
        self.borrow_from.pop(lenderId)
        self.reserve -= amount

    def recollect(self, borrowerId, amount=1):
        self.lend_to.pop(borrowerId)
        self.reserve += amount

def simulate_no_credit(monkeys, timeSteps):
    monkey_history = []
    for _ in range(timeSteps):
        # simulate the activity of a monkey
        for monkey in monkeys:
            if monkey.status == 1:
                if monkey.reserve == 0:  # if a monkey have no reserve it will not be able to climb a tree
                    pass
                elif monkey.reserve > 0:
                    monkey.pick_banana()
                monkey.reserve -= 1  # each monkey will need to consume 1 banana every day
                if monkey.reserve < 0:
                    monkey.status = 0
                else:
                    monkey.rotten_banana()
            else:
                pass

        # Update the monkey group
        for monkey in monkeys:
            if monkey.reserve > 10:
                monkey.reserve -= 5  # if a monkey have more than 10 banana, it will give birth to a new monkey
                monkeys.append(Monkey("alpha", 5))

        monkey_history.append(monkeys)
    return monkey_history

if __name__ == '__main__':
    # initiate system
    monkeys = [Monkey("alpha", 5) for _ in range(100)]

    # Run simulations
    monkeySizeNoCredit = simulate_no_credit(monkeys, 200)

    # plot results
    plt.plot(monkeySizeNoCredit, label="NoCredit")
    plt.xlabel("Time Steps")
    plt.ylabel("Amount of Monkey")
    plt.legend()
    plt.show()



