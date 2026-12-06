import csv
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

FILE = Path(__file__).with_name('study_log.csv')
DAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday',
        'Friday', 'Saturday', 'Sunday']


class StudySession:
    def __init__(self, day, subject, minutes):
        self.day = day
        self.subject = subject
        self.minutes = minutes

    def save(self):
        new_file = not FILE.exists() or FILE.stat().st_size == 0
        with FILE.open('a', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            if new_file:
                writer.writerow(['day', 'subject', 'minutes'])
            writer.writerow([self.day, self.subject, self.minutes])


def add_session():
    try:
        day = int(input('Day (1-7): '))
        subject = input('Subject: ').strip()
        minutes = int(input('Minutes studied: '))
        if not 1 <= day <= 7 or not subject or minutes <= 0:
            raise ValueError
        StudySession(day, subject, minutes).save()
        print('Session saved successfully.')
    except ValueError:
        print('Invalid entry. Use day 1-7, a subject and positive whole minutes.')
    except OSError:
        print('Unable to save the CSV file.')


def load_sessions():
    try:
        data = pd.read_csv(FILE)
        if data.empty:
            print('No saved sessions.')
            return None
        return data
    except FileNotFoundError:
        print('Study log file not found. Add a session first.')
    except (OSError, pd.errors.EmptyDataError, pd.errors.ParserError):
        print('Unable to read the study log.')
    return None


def view_sessions():
    data = load_sessions()
    if data is not None:
        print(data.to_string(index=False))


def grouped_totals(data):
    subjects = data.groupby('subject')['minutes'].sum()
    days = data.groupby('day')['minutes'].sum().sort_index()
    return subjects, days


def show_summary():
    data = load_sessions()
    if data is None:
        return
    minutes = data['minutes'].to_numpy(dtype=int)
    print('Total study time:', np.sum(minutes), 'minutes')
    print(f'Average minutes per session: {np.mean(minutes):.2f}')
    print('Longest session:', np.max(minutes), 'minutes')
    subjects, days = grouped_totals(data)
    print('\nMinutes by subject:')
    print(subjects.to_string())
    print('\nMinutes by day:')
    for day, total in days.items():
        print(f'{DAYS[day - 1]}: {total}')


def display_charts():
    data = load_sessions()
    if data is None:
        return
    subjects, days = grouped_totals(data)
    plt.figure(figsize=(7, 4))
    plt.bar(subjects.index, subjects.values)
    plt.title('Total Study Minutes by Subject')
    plt.xlabel('Subject')
    plt.ylabel('Minutes studied')
    plt.tight_layout()
    plt.savefig(FILE.with_name('subject_chart.png'), dpi=150)
    plt.figure(figsize=(7, 4))
    plt.plot([DAYS[d - 1] for d in days.index], days.values, marker='o')
    plt.title('Total Study Minutes by Recorded Day')
    plt.xlabel('Day')
    plt.ylabel('Minutes studied')
    plt.tight_layout()
    plt.savefig(FILE.with_name('daily_chart.png'), dpi=150)
    print('Charts saved: subject_chart.png and daily_chart.png')
    plt.show()
    plt.close('all')


def main():
    while True:
        print('\n--- Weekly Study Time Tracker ---')
        print('1. Add a session')
        print('2. View saved sessions')
        print('3. Show summary')
        print('4. Display charts')
        print('5. Exit')
        choice = input('Enter choice: ')
        if choice == '1':
            add_session()
        elif choice == '2':
            view_sessions()
        elif choice == '3':
            show_summary()
        elif choice == '4':
            display_charts()
        elif choice == '5':
            print('Goodbye!')
            break
        else:
            print('Invalid choice.')


if __name__ == '__main__':
    main()
