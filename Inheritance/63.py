'''63. File Export System
Problem Statement

Application exports files in multiple formats.

Create:

abstract class Exporter

Child:

PDFExporter
ExcelExporter
CSVExporter'''

import csv
from abc import ABC, abstractmethod

class Exporter(ABC):
  @abstractmethod
  def export(self):
    pass

class PDFExporter(Exporter):
  def export(self):
    print("File exported in PDF format...")

class ExcelExporter(Exporter):
  def export(self):
    print("File exported in Excel format...")

class CSVExporter(Exporter):
  def export(self, data):
    try:  
      with open("result.txt", "a") as f:
        csv.writer(data, f)
        print("Data exported succesfully...")
    except OSError as e:
      print(e)
      
ways = {
  1 : PDFExporter(),
  2 : ExcelExporter(),
  3 : CSVExporter()
}

data = {
  "name" : "Lakshya",
  "age" : 20
}

ways[3].export(data)
      
