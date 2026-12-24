#!/usr/bin/env python3

import os
import sys
import json
import time
import requests
from urllib.parse import quote
from typing import Dict, List, Optional
from pprint import pprint
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

GITHUB_API = "https://api.github.com"

projects_dict = {
    "BEGINNER": {
        "PROJECT-1": "Build a daily task scheduler application using Amazon PartyRock",
        "PROJECT-2": "Build an image labels generator using Amazon Rekognition",
        "PROJECT-3": "Develop a text narrator using Amazon Polly",
        "PROJECT-4": "Build a language translation bot using Amazon Lex",
        "PROJECT-5": "Deploy a bucket list tracker application on AWS Amplify"
    },
    "INTERMEDIATE": {
        "PROJECT-1": "Build an Event Announcement System using SNS, Lambda and API Gateway",
        "PROJECT-2": "Data Pipeline for Processing CSV Files Using S3, Lambda, Glue, and QuickSight",
        "PROJECT-3": "Automated AWS Receipt Processing System",
        "PROJECT-4": "Serverless Cloud Dictionary Application",
        "PROJECT-5": "Two-Tier Website Deployment on AWS using EC2, RDS and ALB"
    },
    "ADVANCED": {
        "PROJECT-1": "Build a CI/CD Pipeline for the 2048 Game using AWS CodePipeline, ECS, and ECR",
        "PROJECT-2": "Stock Market Real-Time Data Analytics Pipeline on AWS",
        "PROJECT-3": "Building & Deploying a Cybersecurity Threat Detection System using Amazon SageMaker",
        "PROJECT-4": "Multi-Cloud Weather Tracker website with Disaster Recovery using Terraform",
        "PROJECT-5": "Traditional 3-Tier WordPress website Deployment on AWS"
    },
    "SUPPORT-ENGINEER": {
        "PROJECT-1": "Containerized LMS Migration and Troubleshooting",
        "PROJECT-2": "Implementing a CI/CD Pipeline for GlobalMart E-Commerce Platform",
        "PROJECT-3": "Proactive Monitoring & Security Auto-Remediation for EC2",
        "PROJECT-4": "Debugging a Broken Serverless Contact Form Workflow",
        "PROJECT-5": "Repair Shop Application Deployment on AWS"
    },
    "SOLUTION-ARCHITECT": {
        "PROJECT-1": "Secure Application Deployment on AWS (Security Pillar)",
        "PROJECT-2": "Highly Available Architecture on AWS (Reliability Pillar)",
        "PROJECT-3": "Real-Time AWS Operations from Slack (Operational Excellence Pillar)",
        "PROJECT-4": "Serverless Inventory Management on AWS (Performance Efficiency Pillar)",
        "PROJECT-5": "Automated Cost Governance on AWS (Cost Optimization Pillar)"
    },
    "DEVOPS-ENGINEER": {
        "PROJECT-1": "Build a Production-Ready CI/CD Pipeline on AWS",
        "PROJECT-2": "Infrastructure as Code (IaC) with Terraform for AWS Environments",
        "PROJECT-3": "Kubernetes Deployment and Autoscaling on Amazon EKS",
        "PROJECT-4": "Configuration Management with Ansible on AWS",
        "PROJECT-5": "Monitoring, Alerting & Incident Response on AWS"
    },
    "SECURITY-ENGINEER": {
        "PROJECT-1": "Secure Web Hosting on AWS: S3, CloudFront & WAF",
        "PROJECT-2": "Identity & Access Security with Cognito and API Gateway",
        "PROJECT-3": "Cloud Threat Detection & Security Audit",
        "PROJECT-4": "Secure File Sharing & Malware Protection",
        "PROJECT-5": "Secrets Management & Encryption for Applications"
    },
    "CLOUD-ENGINEER": {
        "PROJECT-1": "On-Premise Application Migration to AWS",
        "PROJECT-2": "Blue Green and Rolling Infrastructure Deployments",
        "PROJECT-3": "Multi-VPC Networking and PrivateLink Architecture",
        "PROJECT-4": "Event-Driven Order Processing System on AWS",
        "PROJECT-5": "Global Accelerator-Based Multi-Region Failover on AWS"
    },
    "AIML-ENGINEER": {
        "PROJECT-1": "Build a Serverless Smart Inbox with Real-Time Sentiment Analysis",
        "PROJECT-2": "Intelligent FAQ Chatbot using Amazon Bedrock (RAG)",
        "PROJECT-3": "Predicting Customer Subscriptions with Amazon SageMaker",
        "PROJECT-4": "Image Emotion Detector using Hugging Face Vision Transformer",
        "PROJECT-5": "AI-Powered Cloud Learning Assistant using Gemini API"
    },
    "CHETAN": {
        "PROJECT-01": "VPC with Single Public Subnet",
        "PROJECT-02": "Private Subnet with EC2 Access",
        "PROJECT-03": "NAT Gateway for Private Egress",
        "PROJECT-04": "VPC Peering Across Regions",
        "PROJECT-05": "VPC Gateway Endpoint for S3",
        "PROJECT-06": "VPC Interface Endpoint for SQS",
        "PROJECT-07": "VPC PrivateLink SaaS Service",
        "PROJECT-08": "Site-to-Site VPN",
        "PROJECT-09": "Client VPN with Mutual Authentication",
        "PROJECT-10": "Client VPN with Split Tunnel",
        "PROJECT-11": "Transit Gateway Hub and Spoke",
        "PROJECT-12": "Transit Gateway Attachment Routing",
        "PROJECT-13": "Route 53 Custom Domain for Web Server",
        "PROJECT-14": "Route 53 Failover Routing",
        "PROJECT-15": "S3 Static Website with Route 53",
        "PROJECT-16": "ALB with Private Targets",
        "PROJECT-17": "ALB Sticky Sessions",
        "PROJECT-18": "ALB Host-Based Routing",
        "PROJECT-19": "ALB HTTPS with ACM Certificate",
        "PROJECT-20": "ALB Path-Based Routing"
    },
    "PRAVIN-MISHRA": {
        "EPIC-BOOKSTORE": "Epic Bookstore Website"
    }
}

platform_dict = {
    "ZTC": "Zero To Cloud",
    "UDEMY": "Udemy",
    "DMI": "DevOps Micro Internship with Agentic AI by Pravin Mishra"
}

course_dict = {
  "CHETAN": "Chetan Agarwal",
  "BEGINNER": "AWS BEGINNER PROJECTS",
  "INTERMEDIATE": "AWS INTERMEDIATE PROJECTS",
  "ADVANCED": "AWS ADVANCED PROJECTS",
  "SUPPORT-ENGINEER": "AWS SUPPORT ENGINEER PROJECTS",
  "SOLUTION-ARCHITECT": "AWS SOLUTION ARCHIETCT PROJECTS",
  "DEVOPS-ENGINEER": "AWS DEVOPS ENGINEER PROJECTS",
  "SECURITY-ENGINEER": "AWS SECURITY ENGINEER PROJECTS",
  "CLOUD-ENGINEER": "AWS CLOUD ENGINEER PROJECTS",
  "AIML-ENGINEER": "AWS CLOUD AI/ML ENGINEER PROJECTS"
}


def get_relative_time_with_color(dt: datetime) -> str:
    """
    Convert datetime to a date string badge with color coding.
    Displays a compact calendar badge with the date value.
    Color coding based on freshness:
    - Green: < 7 days
    - Yellow: 7-30 days
    - Orange: 30-90 days
    - Red: > 90 days
    """
    now = datetime.now(ZoneInfo("America/New_York"))
    diff = now - dt

    # Calculate time units
    days = diff.days

    # Display the actual date instead of relative time
    time_str = dt.strftime("%Y-%m-%d")

    # Determine flag color based on age
    if days < 7:
        color = "#22c55e"  # Green - very fresh
    elif days < 30:
        color = "#eab308"  # Yellow - recent
    elif days < 90:
        color = "#f97316"  # Orange - getting old
    else:
        color = "#ef4444"  # Red - stale

    # Shields uses '-' as a separator. Escape the date dashes with '--'.
    # Keep the label compact by using a calendar emoji instead of the word "Updated".
    badge_label = quote("📆")
    badge_message = quote(time_str.replace("-", "--"))
    badge_color = color.lstrip("#")
    badge_url = (
        f"https://img.shields.io/badge/{badge_label}-{badge_message}-{badge_color}"
        "?style=flat"
    )

    return (
        f'<br><sub><img alt="{time_str}" '
        f'src="{badge_url}" title="{time_str}" /></sub>'
    )


def github_headers() -> Dict[str, str]:
    token = os.getenv("GITHUB_TOKEN")
    if not token:
        print("❌ GITHUB_TOKEN is not set", file=sys.stderr)
        sys.exit(1)

    return {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }


def fetch_all_repositories(org: str) -> List[Dict]:
    """
    Fetch all repositories in an organization (handles pagination).
    """
    repos: List[Dict] = []
    page = 1
    per_page = 100

    while True:
        url = f"{GITHUB_API}/orgs/{org}/repos"  
        params = {
            "per_page": per_page,
            "page": page,
            "type": "all",
        }

        resp = requests.get(url, headers=github_headers(), params=params)
        resp.raise_for_status()

        batch = resp.json()
        if not batch:
            break

        repos.extend(batch)
        page += 1

    return repos


def fetch_repo_custom_properties(org: str, repo: str) -> Dict[str, str]:
    """
    Fetch custom properties for a repository.
    Enterprise feature.
    """
    url = f"{GITHUB_API}/repos/{org}/{repo}/properties/values"
    resp = requests.get(url, headers=github_headers())

    if resp.status_code == 404:
        # Custom properties not enabled or not accessible
        return {}

    resp.raise_for_status()

    properties = {}
    for item in resp.json():
        properties[item["property_name"]] = item["value"]

    return properties


def fetch_branch_count(org: str, repo: str) -> int:
    """
    Fetch the number of branches for a repository.
    """
    url = f"{GITHUB_API}/repos/{org}/{repo}/branches"
    params = {"per_page": 100, "page": 1}
    
    resp = requests.get(url, headers=github_headers(), params=params)
    
    if resp.status_code == 404:
        return 0
    
    resp.raise_for_status()
    
    # Check if there are more pages
    branches = resp.json()
    total_count = len(branches)
    
    # If there's a Link header with pagination, we need to count all pages
    if 'Link' in resp.headers:
        page = 2
        while True:
            params["page"] = page
            resp = requests.get(url, headers=github_headers(), params=params)
            resp.raise_for_status()
            batch = resp.json()
            if not batch:
                break
            total_count += len(batch)
            page += 1
    
    return total_count

def fetch_open_pr_count(org: str, repo: str) -> int:
    """
    Fetch the number of open pull requests for a repository.
    The repo object itself does not include an open_prs_count field.
    """
    url = f"{GITHUB_API}/repos/{org}/{repo}/pulls"
    params = {"state": "open", "per_page": 100, "page": 1}
    total_count = 0

    while True:
        for attempt in range(3):
            resp = requests.get(url, headers=github_headers(), params=params)
            if not 500 <= resp.status_code < 600 or attempt == 2:
                break
            time.sleep(2**attempt)

        if resp.status_code == 404:
            return 0

        resp.raise_for_status()

        batch = resp.json()
        if not batch:
            break

        total_count += len(batch)

        if len(batch) < params["per_page"]:
            break

        params["page"] += 1

    return total_count


def fetch_latest_release_tag(org: str, repo: str) -> Optional[str]:
    """
    Fetch the latest release tag for a repository.
    Returns None if no release exists or the release is not accessible.
    """
    url = f"{GITHUB_API}/repos/{org}/{repo}/releases/latest"
    resp = requests.get(url, headers=github_headers())

    if resp.status_code == 404:
        return None

    resp.raise_for_status()
    release = resp.json()

    if release.get("tag_name").find("-") > 0:
        return "-".join(release.get("tag_name").split("-")[0:1])

    return release.get("tag_name")


def main() -> None:
    # Support multiple organizations - can be comma-separated env var or default list
    orgs_env = os.getenv("GITHUB_ORGS")
    orgs_env = "subhamay-bhattacharyya,subhamay-bhattacharyya-gha, subhamay-bhattacharyya-tf, subhamay-bhattacharyya-cfn"
    if orgs_env:
        orgs = [org.strip() for org in orgs_env.split(",")]
    else:
        orgs = ["subhamay-bhattacharyya"]  # Default organization(s)
    
    print(f"🔍 Fetching repositories for {len(orgs)} organization(s): {', '.join(orgs)}")
    
    # Dictionary to store repositories by ProjectCategory
    repos_by_category: Dict[str, List[Dict]] = {}

    for org in orgs:
        print(f"\n📂 Processing organization: {org}")
        repos = fetch_all_repositories(org)
        print(f"✅ Found {len(repos)} repositories in {org}\n")

        for repo in repos:
            name = repo["name"]
            print(f"📦 Processing repo: {org}/{name}")

            custom_props = fetch_repo_custom_properties(org, name)

            if custom_props.get("DisplayOnProfile") == "Yes":
                branch_count = fetch_branch_count(org, name)
                open_pr_count = fetch_open_pr_count(org, name)
                latest_release_tag = fetch_latest_release_tag(org, name)
                custom_tags = ""
                if custom_props.get("Tags","").find("|") > 0:
                    tags = custom_props.get("Tags","").split("|")
                    # custom_tags = f'<br>🔹{platform_dict.get(tags[0],"")} 🔹 {course_dict.get(tags[1],"")} 🔹 {projects_dict.get(tags[1],"").get(tags[2],"")}'
                    custom_tags = f'<br>🔹 {projects_dict.get(tags[1],"").get(tags[2],"")}'
                
                # Convert updated_at to relative time with color
                updated_at = repo.get("updated_at")
                if updated_at:
                    # Parse ISO 8601 timestamp and convert to EST
                    utc_time = datetime.fromisoformat(updated_at.replace('Z', '+00:00'))
                    est_time = utc_time.astimezone(ZoneInfo("America/New_York"))
                    last_updated = get_relative_time_with_color(est_time)
                else:
                    last_updated = (
                        '<br><sub><img alt="Updated N/A" '
                        'src="https://img.shields.io/badge/Updated-N%2FA-6b7280?style=flat" '
                        'title="Updated N/A" /></sub>'
                    )

                repo_details = {
                    "name": name,
                    "html_url": repo.get("html_url"),
                    "description": repo.get("description"),
                    "status": custom_props.get("Status"),
                    "cloud_service_provider": "AWS" if custom_props.get("CloudServiceProvider") == "Amazon Web Service" else custom_props.get("CloudServiceProvider"),
                    "maturity": custom_props.get("Maturity"),
                    "notes": f'{custom_props.get("Notes")}{custom_tags}',
                    "last_updated": last_updated,
                    "open_issues": repo.get("open_issues_count"),
                    "branches": branch_count,
                    "open_prs": open_pr_count,
                    "latest_release_tag": latest_release_tag,
                    "size_mb": f"{repo.get('size') / 1024:.2f} MB" if repo.get("size", 0) >= 1024 else f"{repo.get('size', 0)} KB"
                    }
                
                # Get the ProjectCategory, default to "Others" if not set
                project_category = custom_props.get("ProjectCategory", "Others")
                # if project_category.find("GitHub Reusable Action / Workflow") == 0 or \
                #     project_category.find("AWS Complete Project using CloudFormation") == 0 :
                #     project_category += f'( {repo_details.get("maturity","Not Set").capitalize()} )'
                
                # Add repo to the appropriate category list
                if project_category not in repos_by_category:
                    repos_by_category[project_category] = []
                repos_by_category[project_category].append(repo_details)
                # repos_by_category[project_category] = sorted(repos_by_category[project_category], key=lambda x: x['maturity'], reverse=False)
                # repos_by_category[project_category] = sorted(repos_by_category[project_category], key=lambda x: x['open_prs'], reverse=False)


    # Get the repository root (one level up from scripts directory)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.join(script_dir, '..')
    out_dir = os.path.join(repo_root, 'out')
    
    # Create out directory if it doesn't exist
    if not os.path.exists(out_dir):
        os.makedirs(out_dir)

    
    # Revert this block if you want the original unsorted category order.
    # Sort repository categories alphabetically for stable output.
    repos_by_category = {category: repos_by_category[category] for category in sorted(repos_by_category)}

    # Save the complete dictionary to repos_by_category.json
    output_file = os.path.join(out_dir, "repos_by_category.json")
    with open(output_file, "w") as f:
        json.dump(repos_by_category, f, indent=2)
    
    total_repos = sum(len(repos) for repos in repos_by_category.values())
    print(f"\n✅ Saved {total_repos} repositories across {len(repos_by_category)} categories to {output_file}")
    for category, repos_list in repos_by_category.items():
        print(f"   - {category}: {len(repos_list)} repositories")


if __name__ == "__main__":
    main()
