from expLib import main as expenses
import  argparse

tracker = expenses.dtman()
parser = argparse.ArgumentParser()

## add entries
parser.add_argument("--add", help="Add expense entry in the tracker", action="store_true")
parser.add_argument("--de","--description", dest="description" ,help="Help user Add description to their expense")
parser.add_argument("--am" , "--amount" , dest="amount" , type=int , help="Help user add amount to their expenses")

# show entries
parser.add_argument("--sh" , "--show", help="Show Expense from Memory", action="store_true", dest="show")
args = parser.parse_args()


if args.add  and args.description != str and args.amount != None:
   print(tracker.add_entry(args.description, args.amount))

if args.show:
   print(tracker.show())