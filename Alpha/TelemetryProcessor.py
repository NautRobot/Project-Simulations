# Ingestion: Read data from the provided sensor_data.csv file. ; Done
# Data Validation:
# Check for Missing Values (NaN/empty strings) in any column.
# Validate Temperature (°C): Values must be within the acceptable operational range of -20.0 to 100.0. Values outside this range should be flagged as OUTLIER.
# Validate Pressure (kPa): Values must be greater than 0.0. Values <= 0.0 should be flagged as INVALID.
# Cleaning/Processing:
# For rows containing any flagged error (MISSING, OUTLIER, or INVALID), exclude them from the final summary calculations.
# Summary Generation: Calculate and output the following statistics for the CLEANED dataset:
# Count of valid records processed.
# Minimum, Maximum, and Average Temperature (°C).
# Minimum, Maximum, and Average Pressure (kPa).
# Total number of rows flagged due to validation errors (Outliers, Invalid, or Missing).

# Processing Pipeline:
# Ingest Data (Set Data Path) -> Data Validation -> Cleaning -> Summary

class TelemetryProcessor:
    def __init__(self):
        # Self.path exists here to validate that a Data Path has been set and processed before "Processing"
        self.path = None
        self.data = []
        self.timestamps = []
        self.device_ids = []
        self.temps = []
        self.pressures = []
        self.humidities = []

    def set_data_path(self, path):
        self.path = path
        # First Line exists here to prevent the first line from being published;
        firstLine = True
        # Opens the file; "None" means EOF (End Of File)
        with open(path, "r") as file_object:
            for line in file_object:
                # "Processed Line" to remove \n
                pl = line.strip("\n")
                if (not firstLine):
                    self.data.append(pl)
                firstLine = False

    def process_data(self):
        valid_count = 0
        invalid_count = 0
        min_temp = 100
        max_temp = -20.0
        avg_temp = 0
        min_pressure = 999
        max_pressure = 0
        avg_pressure = 0
        if (self.path == None):
            return "Invalid Path. Please Set Data Path Before Processing."
        else:
            for line in self.data:
                raw_data = line.split(",")

                # Process Empty Data
                if '' in raw_data:
                    raw_data[raw_data.index('')] = "MISSING"

                # Process OUTLIER Temperatures
                if (raw_data[2] != "MISSING"):
                    if (float(raw_data[2]) < -20.0 or float(raw_data[2]) > 100.0):
                        raw_data[2] = "OUTLIER"

                # Process INVALID Pressures
                if (raw_data[3] != "MISSING"):
                    if (float(raw_data[3]) <= 0.0):
                        raw_data[3] = 'INVALID'

                if ('INVALID' in raw_data or 'MISSING' in raw_data or 'OUTLIER' in raw_data):
                    raw_data = []
                    invalid_count += 1
                else:
                    self.timestamps.append(raw_data[0])
                    self.device_ids.append(raw_data[1])
                    self.temps.append(raw_data[2])
                    self.pressures.append(raw_data[3])
                    self.humidities.append(raw_data[4])

                    valid_count += 1

                print(raw_data)

            # Gather Min, Max, and Average Temp
            temperatureSum = 0
            pressureSum = 0
            min_temp = min(self.temps)
            max_temp = max(self.temps)

            for i in self.temps:
                temperatureSum += float(i)
            for j in self.pressures:
                pressureSum += float(j)

            avg_temp = (temperatureSum / len(self.temps))

            # Gather Min, Max, Avg Temp
            min_pressure = min(self.pressures)
            max_pressure = max(self.pressures)
            avg_pressure = (pressureSum / len(self.pressures))

            # print(self.data)
        print("Invalid Rows Analyzed: %s" % invalid_count)
        print("Valid Rows Analyzed: %s" % valid_count)
        print("Average Temperature: %s, Minimum Temperature: %s, Maxmimum Temperature: %s" % (avg_temp, min_temp, max_temp))
        print("Average Pressure: %s, Minimum Pressure: %s, Maxmimum Pressure: %s" % (avg_pressure, min_pressure, max_pressure))

tp = TelemetryProcessor()
tp.set_data_path("data.csv")
tp.process_data()