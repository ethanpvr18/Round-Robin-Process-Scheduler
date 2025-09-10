import pandas as pd
from random import randint

def showTable(processes):
    df = pd.DataFrame(processes,
                      columns=['serviceT',
                               'arrivalT',
                               'startT',
                               'endT',
                               'initialWaitT',
                               'totalWaitT',
                               'turnaroundT',
                               'remainingT',
                               'finished'])
    df.index = [f"p{i + 1}" for i in range(len(df))]
    df.reset_index(inplace=True)
    df.rename(columns={'index': 'ID'}, inplace=True)
    return df

def generateAvgTimes(processes):
    avgInterArrivalT = 0
    avgServiceT = 0
    avgTurnaroundT = 0
    avgTotalWaitT = 0
    for time in interarrival_times:
        avgInterArrivalT += time
    for process in processes:
        avgServiceT += process[0]
        avgTurnaroundT += process[6]
        avgTotalWaitT += process[5]
    avgInterArrivalT = avgInterArrivalT / len(interarrival_times)
    avgServiceT = avgServiceT / len(processes)
    avgTurnaroundT = avgTurnaroundT / len(processes)
    avgTotalWaitT = avgTotalWaitT / len(processes)
    dfAvg = pd.DataFrame([[avgInterArrivalT,
                           avgServiceT,
                           avgTurnaroundT,
                           avgTotalWaitT]],
                         columns=['average interarrival time',
                                  'average service times',
                                  'average Turnaround time',
                                  'average TotalWait time'])
    return dfAvg

def addProcess(serviceT, arrivalT, startT, endT, initialWaitT, totalWaitT, turnaroundT, remainingT, finished):
    # Create a new process [serviceT, arrivalT, startT, endT, initialWaitT, totalWaitT, turnaroundT, remainingT, finished]
    process = [serviceT,
               arrivalT,
               startT,
               endT,
               initialWaitT,
               totalWaitT,
               turnaroundT,
               remainingT,
               finished]

    # Add new process to the list of processes
    processes.append(process)
    return

clock = 0
quantum = 2
cs = 0

interarrival_times = []
arrival_times = [0]
for i in range(1, 100):
    interarrival_times.append(randint(5, 10))
for i in range(1, 100):
    arrival_times.append(arrival_times[i - 1] + interarrival_times[i - 1])

service_times = []
for i in range(0, 100):
    service_times.append(randint(4, 8))

processes = []
for i in range(0, 100):
    addProcess(service_times[i], arrival_times[i], None, None, 0, 0, 0, service_times[i], False)

toComplete = len(processes)

def end(process):
    # Set end time
    process[3] = clock
    # Set stats
    # Initial Wait Time
    process[4] = process[2] - process[1]
    # Total Wait Time
    process[5] = process[3] - process[0] - process[1]
    # Turnaround Time
    process[6] = process[3] - process[1]
    # Move to completed
    process[8] = True
    return process

# Go through incomplete processes
while toComplete > 0:
    worked = False
    for process in processes:
        # Are there processes that need to be executed?
        if toComplete < 1:
            break
        # Is the process not finished and is the arrival time met?
        if process[8] == False and process[1] <= clock:
            # What amount of work can be done?
            work = min(process[7], quantum)
            worked = True
            # Is this the first time?
            if process[2] is None:
                # Set startT
                process[2] = clock
            # Subtract work from remaining time and add to clock
            process[7] -= work
            clock += work
            clock += cs
            # Is this the last time?
            if process[7] == 0:
                # End process and mark complete
                process = end(process)
                toComplete -= 1
    # Tick clock by 1
    if not worked:
        clock += 1

df = showTable(processes)
print(df.to_string(index=False) + "\n")

dfAvg = generateAvgTimes(processes)
print(dfAvg.to_string(index=False) + "\n")

