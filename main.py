import os
import time
import hashlib

class FileMonitor:
    def __init__(self, directory):
        self.directory = directory
        self.files = self.get_files()

    def get_files(self):
        files = {}
        for filename in os.listdir(self.directory):
            filepath = os.path.join(self.directory, filename)
            if os.path.isfile(filepath):
                with open(filepath, 'rb') as file:
                    files[filename] = hashlib.md5(file.read()).hexdigest()
        return files

    def monitor(self):
        while True:
            new_files = self.get_files()
            for filename, hash in new_files.items():
                if filename not in self.files:
                    print(f"New file added: {filename}")
                elif new_files[filename] != self.files[filename]:
                    print(f"File changed: {filename}")
            self.files = new_files
            time.sleep(5)

def main():
    directory = '/path/to/monitor'
    monitor = FileMonitor(directory)
    monitor.monitor()

import threading

class FileChangeMonitorThread(threading.Thread):
    def __init__(self, monitor):
        threading.Thread.__init__(self)
        self.monitor = monitor

    def run(self):
        self.monitor.monitor()

if __name__ == '__main__':
    directory = '/path/to/monitor'
    monitor = FileMonitor(directory)
    thread = FileChangeMonitorThread(monitor)
    thread.start()

def get_size(filename):
    return os.path.getsize(filename)

def get_modified_time(filename):
    return os.path.getmtime(filename)

def get_file_info(filename):
    return {
        'size': get_size(filename),
        'modified_time': get_modified_time(filename)
    }

class FileChangeDetails:
    def __init__(self, filename):
        self.filename = filename
        self.info = get_file_info(filename)

    def get_details(self):
        return self.info

class FileMonitorDetails:
    def __init__(self, directory):
        self.directory = directory
        self.files = self.get_files()

    def get_files(self):
        files = {}
        for filename in os.listdir(self.directory):
            filepath = os.path.join(self.directory, filename)
            if os.path.isfile(filepath):
                files[filename] = FileChangeDetails(filepath)
        return files

    def monitor(self):
        while True:
            new_files = self.get_files()
            for filename, details in new_files.items():
                if filename not in self.files:
                    print(f"New file added: {filename}")
                elif new_files[filename].get_details() != self.files[filename].get_details():
                    print(f"File changed: {filename}")
            self.files = new_files
            time.sleep(5)

def main_details():
    directory = '/path/to/monitor'
    monitor = FileMonitorDetails(directory)
    monitor.monitor()