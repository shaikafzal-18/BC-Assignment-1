
import hashlib
import json
from datetime import datetime


# -----------------------------
# VOTER CLASS
# -----------------------------
class Voter:
    def __init__(self, voter_id, name):
        self.voter_id = voter_id
        self.name = name
        self.has_voted = False


# -----------------------------
# CANDIDATE CLASS
# -----------------------------
class Candidate:
    def __init__(self, candidate_id, name):
        self.candidate_id = candidate_id
        self.name = name
        self.vote_count = 0


# -----------------------------
# BLOCK CLASS
# -----------------------------
class Block:
    def __init__(self, index, timestamp, transactions,
                 previous_hash):
        self.index = index
        self.timestamp = timestamp
        self.transactions = transactions
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_data = {
            "index": self.index,
            "timestamp": self.timestamp,
            "transactions": self.transactions,
            "previous_hash": self.previous_hash
        }

        encoded_data = json.dumps(
            block_data, sort_keys=True
        ).encode()

        return hashlib.sha256(encoded_data).hexdigest()


# -----------------------------
# BLOCKCHAIN CLASS
# -----------------------------
class Blockchain:
    def __init__(self):
        self.chain = []
        self.create_genesis_block()

    def create_genesis_block(self):
        genesis_block = Block(
            0,
            str(datetime.now()),
            ["Genesis Block"],
            "0"
        )
        self.chain.append(genesis_block)

    def get_latest_block(self):
        return self.chain[-1]

    def add_block(self, transactions):
        previous_block = self.get_latest_block()

        new_block = Block(
            len(self.chain),
            str(datetime.now()),
            transactions,
            previous_block.hash
        )

        self.chain.append(new_block)

    def validate_chain(self):
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]

            # Check current block hash
            if current_block.hash != current_block.calculate_hash():
                return False

            # Check previous block hash
            if current_block.previous_hash != previous_block.hash:
                return False

        # Validate genesis block too
        genesis = self.chain[0]
        if genesis.hash != genesis.calculate_hash():
            return False

        return True

    def display_chain(self):
        print("\n========== BLOCKCHAIN ==========")

        for block in self.chain:
            print("\nBlock Number:", block.index)
            print("Timestamp:", block.timestamp)
            print("Transactions:")

            for transaction in block.transactions:
                print(" ", transaction)

            print("Previous Hash:", block.previous_hash)
            print("Current Hash:", block.hash)
            print("--------------------------------")

        print("================================")


# -----------------------------
# VOTING MANAGEMENT SYSTEM
# -----------------------------
class VotingSystem:
    def __init__(self):
        self.voters = {}
        self.candidates = {}
        self.blockchain = Blockchain()

    # Add Candidate
    def add_candidate(self):
        print("\n----- ADD CANDIDATE -----")

        candidate_id = input("Enter Candidate ID: ").strip()

        if not candidate_id:
            print("Candidate ID cannot be empty!")
            return

        if candidate_id in self.candidates:
            print("Error: Candidate ID already exists!")
            return

        name = input("Enter Candidate Name: ").strip()

        if not name:
            print("Candidate name cannot be empty!")
            return

        candidate = Candidate(candidate_id, name)
        self.candidates[candidate_id] = candidate

        print("Candidate added successfully!")

    # Add Voter
    def add_voter(self):
        print("\n----- ADD VOTER -----")

        voter_id = input("Enter Voter ID: ").strip()

        if not voter_id:
            print("Voter ID cannot be empty!")
            return

        if voter_id in self.voters:
            print("Error: Voter ID already exists!")
            return

        name = input("Enter Voter Name: ").strip()

        if not name:
            print("Voter name cannot be empty!")
            return

        voter = Voter(voter_id, name)
        self.voters[voter_id] = voter

        print("Voter added successfully!")

    # Cast Vote
    def cast_vote(self):
        print("\n----- CAST VOTE -----")

        if not self.voters:
            print("No voters registered!")
            return

        if not self.candidates:
            print("No candidates available!")
            return

        voter_id = input("Enter Voter ID: ").strip()

        if voter_id not in self.voters:
            print("Error: Voter not found!")
            return

        voter = self.voters[voter_id]

        if voter.has_voted:
            print("Error: This voter has already voted!")
            return

        print("\nAvailable Candidates:")

        for candidate in self.candidates.values():
            print(
                candidate.candidate_id,
                "-",
                candidate.name
            )

        candidate_id = input(
            "\nEnter Candidate ID to vote: "
        ).strip()

        if candidate_id not in self.candidates:
            print("Error: Invalid Candidate ID!")
            return

        candidate = self.candidates[candidate_id]

        # Create voting transaction
        transaction = {
            "voter_id": voter.voter_id,
            "candidate_id": candidate.candidate_id,
            "candidate_name": candidate.name,
            "vote_time": str(datetime.now())
        }

        # Add transaction to blockchain
        self.blockchain.add_block([transaction])

        # Update voting records
        voter.has_voted = True
        candidate.vote_count += 1

        print("\nVote cast successfully!")
        print("Your vote has been recorded in the blockchain.")

    # Display Candidates and Results
    def display_results(self):
        print("\n----- VOTING RESULTS -----")

        if not self.candidates:
            print("No candidates registered.")
            return

        for candidate in self.candidates.values():
            print(
                candidate.candidate_id,
                "-",
                candidate.name,
                "| Votes:",
                candidate.vote_count
            )

    # Main Menu
    def menu(self):
        while True:
            print("\n================================")
            print("   BLOCKCHAIN VOTING SYSTEM")
            print("================================")
            print("1. Add Candidate")
            print("2. Add Voter")
            print("3. Cast Vote")
            print("4. Print Blockchain")
            print("5. Validate Chain")
            print("6. Display Voting Results")
            print("7. Exit")
            print("================================")

            choice = input("Enter your choice (1-7): ").strip()

            if choice == "1":
                self.add_candidate()

            elif choice == "2":
                self.add_voter()

            elif choice == "3":
                self.cast_vote()

            elif choice == "4":
                self.blockchain.display_chain()

            elif choice == "5":
                if self.blockchain.validate_chain():
                    print("\nBlockchain is VALID!")
                else:
                    print("\nWARNING: Blockchain is INVALID!")

            elif choice == "6":
                self.display_results()

            elif choice == "7":
                print("\nThank you for using the Voting System!")
                break

            else:
                print("\nInvalid choice! Please enter 1-7.")


# -----------------------------
# MAIN PROGRAM
# -----------------------------
if __name__ == "__main__":
    voting_system = VotingSystem()
    voting_system.menu()
