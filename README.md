# Data Redundancy Removal System

A cloud-based file redundancy detection and storage optimization system built using Python, Streamlit, and AWS S3. The application identifies duplicate files using SHA-256 hashing and uploads only unique files to Amazon S3.

## 🚀 Live Demo

**Live Application:** http://65.0.206.200:8501/#data-redundancy-removal-system



## 📌 Project Overview

The Data Redundancy Removal System is designed to detect duplicate files and reduce unnecessary storage consumption.

Users can upload multiple files through a Streamlit web interface. The application calculates SHA-256 hashes to identify identical files, separates unique and duplicate files, and uploads only unique files to a private Amazon S3 bucket.

The application is deployed on an AWS EC2 instance and uses an IAM Role for secure access to Amazon S3.

## ✨ Key Features

- **Multiple File Upload:** Upload multiple files through a web interface.
- **Duplicate Detection:** Identify duplicate files using SHA-256 hashing.
- **Unique File Identification:** Separate unique files from duplicate files.
- **Storage Optimization:** Upload only unique files to Amazon S3.
- **AWS S3 Integration:** Store files securely in a private S3 bucket.
- **Cloud Deployment:** Application hosted on AWS EC2.
- **Secure AWS Access:** Uses EC2 IAM Role instead of hardcoded AWS credentials.
- **Interactive Dashboard:** Streamlit-based user interface.
- **Duplicate Reports:** Display duplicate and unique file information.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend logic |
| Streamlit | Web interface |
| Boto3 | AWS SDK for Python |
| SHA-256 | Duplicate file detection |
| Amazon S3 | Cloud file storage |
| Amazon EC2 | Application hosting |
| AWS IAM | Secure AWS permissions |
| Ubuntu 24.04 | EC2 operating system |
| Git & GitHub | Version control |

## 🏗️ System Architecture

The application follows a simple cloud-based architecture.

**Workflow:**

1. User accesses the Streamlit application.
2. User uploads multiple files.
3. Python processes the uploaded files.
4. SHA-256 hashing identifies duplicate files.
5. The system separates unique and duplicate files.
6. Only unique files are uploaded to Amazon S3.
7. Results are displayed on the Streamlit dashboard.

### Architecture Diagram

![Project Architecture](https://github.com/Rajjan-kumar-26/CodeAlpha_Data_Redundancy_Removal/blob/f740d9b29d341cf717ad1cc0c866bcc25beed12a/project%20screnshot/AWS%20Data%20Redundancy%20Removal%20Architecture.png)

*Add your complete AWS architecture diagram here.*

## 📸 Project Screenshots

### 1. Application Dashboard

![Dashboard](https://github.com/Rajjan-kumar-26/CodeAlpha_Data_Redundancy_Removal/blob/4b4646876b77617ae71f91d1af81711792a33ef2/project%20screnshot/Screenshot%202026-12-10%20145915.png)

### 2. File Upload Interface

![File Upload](https://github.com/Rajjan-kumar-26/CodeAlpha_Data_Redundancy_Removal/blob/f740d9b29d341cf717ad1cc0c866bcc25beed12a/project%20screnshot/scanning.png)

![](https://github.com/Rajjan-kumar-26/CodeAlpha_Data_Redundancy_Removal/blob/7e3d8cfd8fecdb13eb3be24d0e34a1d5ed1fd3de/project%20screnshot/upload-se-uniq.png)

### 3. Duplicate Detection Results

![Duplicate Detection](https://github.com/Rajjan-kumar-26/CodeAlpha_Data_Redundancy_Removal/blob/f740d9b29d341cf717ad1cc0c866bcc25beed12a/project%20screnshot/dupli-data.png)

### 4. Unique Files Results

![Unique Files](https://github.com/Rajjan-kumar-26/CodeAlpha_Data_Redundancy_Removal/blob/f740d9b29d341cf717ad1cc0c866bcc25beed12a/project%20screnshot/scanning.png)

### 5. AWS S3 Bucket

![AWS S3 Storage](https://github.com/Rajjan-kumar-26/CodeAlpha_Data_Redundancy_Removal/blob/7e3d8cfd8fecdb13eb3be24d0e34a1d5ed1fd3de/project%20screnshot/Screenshot%202026-12-10%20150724.png)



![](https://github.com/Rajjan-kumar-26/CodeAlpha_Data_Redundancy_Removal/blob/7e3d8cfd8fecdb13eb3be24d0e34a1d5ed1fd3de/project%20screnshot/s3-uploads.png)
### 6. AWS EC2 Deployment

![EC2 Deployment](https://github.com/Rajjan-kumar-26/CodeAlpha_Data_Redundancy_Removal/blob/7e3d8cfd8fecdb13eb3be24d0e34a1d5ed1fd3de/project%20screnshot/ec2-launch.png)

![](https://github.com/Rajjan-kumar-26/CodeAlpha_Data_Redundancy_Removal/blob/7e3d8cfd8fecdb13eb3be24d0e34a1d5ed1fd3de/project%20screnshot/ec2-network.png)

![](https://github.com/Rajjan-kumar-26/CodeAlpha_Data_Redundancy_Removal/blob/7e3d8cfd8fecdb13eb3be24d0e34a1d5ed1fd3de/project%20screnshot/ec2-connect.png)




> Note: Replace the image paths with your actual screenshots.

## ☁️ AWS Cloud Infrastructure

The project uses the following AWS services:

| AWS Service | Configuration / Usage |
|---|---|
| Amazon EC2 | Hosts the Streamlit application |
| Amazon S3 | Stores unique uploaded files |
| AWS IAM | Provides secure S3 access |
| Boto3 | Connects Python application with AWS |

**Deployment Details:**

- EC2 Instance Name: `data-redundancy-server`
- Operating System: Ubuntu 24.04
- Instance Type: t2.micro
- Storage: 8 GB gp3
- AWS Region: ap-south-1
- S3 Bucket: `codealpha-data-redundancy-rajjan-2026`
- IAM Role: `DataRedundancyEC2Role`
- Application Port: 8501

## 📂 Project Structure

```text
data-redundancy-removal-system/
│
├── src/
│   ├── main.py
│   ├── duplicate_checker.py
│   └── s3_handler.py
│
├── uploads/
├── reports/
│
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Rajjan-kumar-26/data-redundancy-removal-system.git
```

### 2. Navigate to Project Directory

```bash
cd data-redundancy-removal-system
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure AWS Access

For local development, configure AWS credentials using an appropriate IAM user or profile.

For EC2 deployment, the application uses an attached IAM Role.

### 5. Configure Environment Variables

Set the following configuration:

```env
AWS_REGION=ap-south-1
S3_BUCKET_NAME=codealpha-data-redundancy-rajjan-2026
```

### 6. Run the Application

```bash
streamlit run src/main.py

![](https://github.com/Rajjan-kumar-26/CodeAlpha_Data_Redundancy_Removal/blob/7e3d8cfd8fecdb13eb3be24d0e34a1d5ed1fd3de/project%20screnshot/cmd%20(4).png)
```
![](https://github.com/Rajjan-kumar-26/CodeAlpha_Data_Redundancy_Removal/blob/7e3d8cfd8fecdb13eb3be24d0e34a1d5ed1fd3de/project%20screnshot/cmd%20(5).png)
## 🔐 Security Considerations

- AWS access is managed through IAM permissions.
- EC2 uses an attached IAM Role for S3 access.
- S3 bucket is configured for private storage.
- AWS secret keys are not hardcoded in application code.
- Only unique files are uploaded to cloud storage.

## 🔍 Duplicate Detection Logic

![](https://github.com/Rajjan-kumar-26/CodeAlpha_Data_Redundancy_Removal/blob/7e3d8cfd8fecdb13eb3be24d0e34a1d5ed1fd3de/project%20screnshot/dupli-data.png)

The system uses the SHA-256 cryptographic hashing algorithm.

Each uploaded file is read in binary chunks and its hash is calculated.

Files with identical SHA-256 hashes are identified as duplicate files.

This approach detects content-identical files even when their filenames are different.

**Important:** The application identifies duplicates but does not automatically delete original or duplicate files.


## 🎯 Project Objectives

- Reduce unnecessary cloud storage consumption.
- Detect duplicate files efficiently.
- Understand Python-based file processing.
- Integrate Python applications with AWS S3.
- Deploy cloud applications using Amazon EC2.
- Implement secure AWS access using IAM Roles.

## 🚀 Future Improvements

- File deletion and cleanup with user confirmation.
- Storage savings calculation.
- File comparison dashboard.
- Duplicate detection history.
- User authentication.
- Improved monitoring and logging.
- Automated storage reports.

## 👨‍💻 Developer

**Rajjan Kumar**

- GitHub: [Rajjan-kumar-26](https://github.com/Rajjan-kumar-26)
- LinkedIn: [Connect on LinkedIn](https://www.linkedin.com/in/rajjan-tiwari-b337b033b/)

## 📜 Internship Project

Developed as part of the **CodeAlpha Cloud Computing Internship**.

---

⭐ If you find this project useful, consider giving it a star on GitHub!
