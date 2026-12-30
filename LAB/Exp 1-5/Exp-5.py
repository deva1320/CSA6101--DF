
# Digital Forensic Investigation Lifecycle Report

stages = [
    "Identification",
    "Collection",
    "Examination",
    "Analysis",
    "Reporting"
]

descriptions = [
    "Identify potential sources of digital evidence.",
    "Collect digital evidence securely.",
    "Examine collected evidence using forensic tools.",
    "Analyze evidence to find useful information.",
    "Prepare and present the investigation report."
]

print("DIGITAL FORENSIC INVESTIGATION REPORT")
print("======================================")

for i in range(len(stages)):
    print("\nStage", i + 1, ":", stages[i])
    print("Description:", descriptions[i])

print("\n======================================")
print("Investigation Lifecycle Report Generated")
