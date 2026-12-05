---
title: 'Experience & Vita'
date: 2024-05-19
type: landing

# Canonical certification metadata; the CV generator refreshes the scrolling display.
certifications:
- name: AWS Certified Cloud Practitioner
  issuer: Amazon Web Services (AWS)
  issue_date: 2026-08
  expiry_date: 2029-08
  credential_id: 11193d42-f55a-463d-8bae-37900a75808d
  credential_url: https://www.credly.com/badges/11193d42-f55a-463d-8bae-37900a75808d/
  issuer_url: https://aws.amazon.com/certification/
  icon: /media/icons/brands/amazon_aws.svg
- name: Data Center Certified Associate (DDCA)
  issuer: Schneider Electric
  issue_date: 2026-08
  expiry_date: null
  credential_id: www.se.com/us/en/about-us/university/
  credential_url: https://www.se.com/us/en/about-us/university/
  icon: /media/icons/brands/schneider_electric.svg
- name: AWS Certified AI Practitioner
  issuer: Amazon Web Services (AWS)
  issue_date: 2026-08
  expiry_date: null
  credential_id: b827b2aa-21d6-4519-861a-382fe24a38e5
  credential_url: https://www.credly.com/badges/b827b2aa-21d6-4519-861a-382fe24a38e5/
  issuer_url: https://aws.amazon.com/certification/
  icon: /media/icons/brands/amazon_aws.svg
- name: 'UBS Certificate: Certified Engineer (Gold)'
  issuer: null
  issue_date: null
  expiry_date: null
  credential_id: null
  credential_url: https://www.credly.com/badges/431d9fc0-bf95-40a0-8a38-b4ec423b8082/
  icon: /media/icons/certifications/ubs.svg
- name: 'UBS Certificate: Certified Engineer (Silver)'
  issuer: null
  issue_date: null
  expiry_date: null
  credential_id: null
  credential_url: https://www.credly.com/badges/12be485c-b8a2-4476-855e-09c39504930b/
  icon: /media/icons/certifications/ubs.svg
- name: Project Management Professional (PMP)
  issuer: null
  issue_date: null
  expiry_date: null
  credential_id: null
  credential_url: https://www.credly.com/badges/56d47be1-38ca-4d7b-bce5-876843938cb3/
  icon: /media/icons/certifications/pmp.svg
- name: 'Microsoft Certified: Security Compliance, and  Identity Fundamentals'
  issuer: null
  issue_date: null
  expiry_date: null
  credential_id: null
  credential_url: https://www.credly.com/badges/b290b8dc-1554-4947-99fa-dc518e80b1ee
  icon: /media/icons/certifications/microsoft.svg
- name: 'UBS Certificate: Certified Engineer'
  issuer: null
  issue_date: null
  expiry_date: null
  credential_id: null
  credential_url: https://www.credly.com/earner/earned/badge/03c38e82-5a29-4655-9277-455f7b94b102
  icon: /media/icons/certifications/ubs.svg
- name: 'GitLab Certificate: Certified CI/CD Specialist'
  issuer: null
  issue_date: null
  expiry_date: null
  credential_id: null
  credential_url: https://www.credly.com/earner/earned/badge/6667c1f7-5f7a-47d5-88b3-e243186ee31d
  icon: /media/icons/certifications/gitlab.svg
- name: 'GitLab Certificate: Certified Associate'
  issuer: null
  issue_date: null
  expiry_date: null
  credential_id: null
  credential_url: https://www.credly.com/earner/earned/badge/e8e337aa-6980-4999-be11-793e1fa27d3c
  icon: /media/icons/certifications/gitlab.svg
- name: 'ISTQB Board: Certified Tester'
  issuer: null
  issue_date: null
  expiry_date: null
  credential_id: null
  credential_url: https://www.certible.com/verify/4735d201ae3995c67b0fbd92d54a73c6/
  icon: /media/icons/certifications/istqb.svg
- name: 'Hackerrank Certificate: SQL (Advanced)'
  issuer: null
  issue_date: null
  expiry_date: null
  credential_id: null
  credential_url: https://www.hackerrank.com/certificates/ebec89f9ec25
  icon: /media/icons/certifications/hackerrank.svg
- name: 'Microsoft Certified: Azure AI Fundamentals'
  issuer: null
  issue_date: null
  expiry_date: null
  credential_id: null
  credential_url: https://www.credly.com/badges/a407b848-0df0-447d-b951-64f50e0a992d
  icon: /media/icons/certifications/microsoft.svg
- name: 'Microsoft Certified: Azure Data Fundamentals'
  issuer: null
  issue_date: null
  expiry_date: null
  credential_id: null
  credential_url: https://www.credly.com/badges/4cad5e73-97fe-473f-a5cd-185e328ab5b5
  icon: /media/icons/certifications/microsoft.svg
- name: 'Microsoft Certified: Azure Fundamentals'
  issuer: null
  issue_date: null
  expiry_date: null
  credential_id: null
  credential_url: https://www.credly.com/badges/faa0ff22-16a4-4733-932e-939b7425a7dd
  icon: /media/icons/certifications/microsoft.svg
- name: Professional Scrum Master I (PSM I)
  issuer: null
  issue_date: null
  expiry_date: null
  credential_id: null
  credential_url: https://www.credly.com/badges/279b67e1-2899-4313-9814-0055ce0f60bc
  icon: /media/icons/certifications/scrum.svg
- name: Genomic Data Science Spezialisierung
  issuer: null
  issue_date: null
  expiry_date: null
  credential_id: null
  credential_url: https://www.coursera.org/account/accomplishments/specialization/certificate/LJVYZADRCV89
  icon: /media/icons/certifications/coursera.svg


design:
  # Section spacing
  spacing: '5rem'

# Page sections
sections:
  - block: collection
    content:
      title:  
      text: <br><br><br><br>
      filters:
        folders:
          - project
    design:
      view: article-grid
      fill_image: false
      columns: 3
      background:
        color: black
        image:
          # Add your image background to `assets/media/`.
          filename: banner/cv_6.png
          filters:
            brightness: 1.0
          size: cover
          position: center
          parallax: false


  - block: skills
    content:
      title: 'Hard Skills'
      text: ''
      # Choose a user to display skills from (a folder name within `content/authors/`)
      username: admin
    design:
      columns: '3'


  - block: collection
    content:
      title: Industry Certifications
      filters:
        folders:
          - project
      text: |
        <marquee behavior="alternate" direction="left" SCROLLAMOUNT="3">
        <table><tr>
        <td style="min-width:240px;max-width:320px;padding:1rem;vertical-align:top;overflow-wrap:anywhere"><a href="https://www.credly.com/badges/11193d42-f55a-463d-8bae-37900a75808d/">AWS Certified Cloud Practitioner</a><br>Amazon Web Services (AWS)<br><img src="/media/icons/brands/amazon_aws.svg" width="50" height="50" alt="" /></td>
        <td style="min-width:240px;max-width:320px;padding:1rem;vertical-align:top;overflow-wrap:anywhere"><a href="https://www.se.com/us/en/about-us/university/">Data Center Certified Associate (DDCA)</a><br>Schneider Electric<br><img src="/media/icons/brands/schneider_electric.svg" width="50" height="50" alt="" /></td>
        <td style="min-width:240px;max-width:320px;padding:1rem;vertical-align:top;overflow-wrap:anywhere"><a href="https://www.credly.com/badges/b827b2aa-21d6-4519-861a-382fe24a38e5/">AWS Certified AI Practitioner</a><br>Amazon Web Services (AWS)<br><img src="/media/icons/brands/amazon_aws.svg" width="50" height="50" alt="" /></td>
        <td style="min-width:240px;max-width:320px;padding:1rem;vertical-align:top;overflow-wrap:anywhere"><a href="https://www.credly.com/badges/431d9fc0-bf95-40a0-8a38-b4ec423b8082/">UBS Certificate: Certified Engineer (Gold)</a><br><img src="/media/icons/certifications/ubs.svg" width="50" height="50" alt="" /></td>
        <td style="min-width:240px;max-width:320px;padding:1rem;vertical-align:top;overflow-wrap:anywhere"><a href="https://www.credly.com/badges/12be485c-b8a2-4476-855e-09c39504930b/">UBS Certificate: Certified Engineer (Silver)</a><br><img src="/media/icons/certifications/ubs.svg" width="50" height="50" alt="" /></td>
        <td style="min-width:240px;max-width:320px;padding:1rem;vertical-align:top;overflow-wrap:anywhere"><a href="https://www.credly.com/badges/56d47be1-38ca-4d7b-bce5-876843938cb3/">Project Management Professional (PMP)</a><br><img src="/media/icons/certifications/pmp.svg" width="50" height="50" alt="" /></td>
        <td style="min-width:240px;max-width:320px;padding:1rem;vertical-align:top;overflow-wrap:anywhere"><a href="https://www.credly.com/badges/b290b8dc-1554-4947-99fa-dc518e80b1ee">Microsoft Certified: Security Compliance, and  Identity Fundamentals</a><br><img src="/media/icons/certifications/microsoft.svg" width="50" height="50" alt="" /></td>
        <td style="min-width:240px;max-width:320px;padding:1rem;vertical-align:top;overflow-wrap:anywhere"><a href="https://www.credly.com/earner/earned/badge/03c38e82-5a29-4655-9277-455f7b94b102">UBS Certificate: Certified Engineer</a><br><img src="/media/icons/certifications/ubs.svg" width="50" height="50" alt="" /></td>
        <td style="min-width:240px;max-width:320px;padding:1rem;vertical-align:top;overflow-wrap:anywhere"><a href="https://www.credly.com/earner/earned/badge/6667c1f7-5f7a-47d5-88b3-e243186ee31d">GitLab Certificate: Certified CI/CD Specialist</a><br><img src="/media/icons/certifications/gitlab.svg" width="50" height="50" alt="" /></td>
        <td style="min-width:240px;max-width:320px;padding:1rem;vertical-align:top;overflow-wrap:anywhere"><a href="https://www.credly.com/earner/earned/badge/e8e337aa-6980-4999-be11-793e1fa27d3c">GitLab Certificate: Certified Associate</a><br><img src="/media/icons/certifications/gitlab.svg" width="50" height="50" alt="" /></td>
        <td style="min-width:240px;max-width:320px;padding:1rem;vertical-align:top;overflow-wrap:anywhere"><a href="https://www.certible.com/verify/4735d201ae3995c67b0fbd92d54a73c6/">ISTQB Board: Certified Tester</a><br><img src="/media/icons/certifications/istqb.svg" width="50" height="50" alt="" /></td>
        <td style="min-width:240px;max-width:320px;padding:1rem;vertical-align:top;overflow-wrap:anywhere"><a href="https://www.hackerrank.com/certificates/ebec89f9ec25">Hackerrank Certificate: SQL (Advanced)</a><br><img src="/media/icons/certifications/hackerrank.svg" width="50" height="50" alt="" /></td>
        <td style="min-width:240px;max-width:320px;padding:1rem;vertical-align:top;overflow-wrap:anywhere"><a href="https://www.credly.com/badges/a407b848-0df0-447d-b951-64f50e0a992d">Microsoft Certified: Azure AI Fundamentals</a><br><img src="/media/icons/certifications/microsoft.svg" width="50" height="50" alt="" /></td>
        <td style="min-width:240px;max-width:320px;padding:1rem;vertical-align:top;overflow-wrap:anywhere"><a href="https://www.credly.com/badges/4cad5e73-97fe-473f-a5cd-185e328ab5b5">Microsoft Certified: Azure Data Fundamentals</a><br><img src="/media/icons/certifications/microsoft.svg" width="50" height="50" alt="" /></td>
        <td style="min-width:240px;max-width:320px;padding:1rem;vertical-align:top;overflow-wrap:anywhere"><a href="https://www.credly.com/badges/faa0ff22-16a4-4733-932e-939b7425a7dd">Microsoft Certified: Azure Fundamentals</a><br><img src="/media/icons/certifications/microsoft.svg" width="50" height="50" alt="" /></td>
        <td style="min-width:240px;max-width:320px;padding:1rem;vertical-align:top;overflow-wrap:anywhere"><a href="https://www.credly.com/badges/279b67e1-2899-4313-9814-0055ce0f60bc">Professional Scrum Master I (PSM I)</a><br><img src="/media/icons/certifications/scrum.svg" width="50" height="50" alt="" /></td>
        <td style="min-width:240px;max-width:320px;padding:1rem;vertical-align:top;overflow-wrap:anywhere"><a href="https://www.coursera.org/account/accomplishments/specialization/certificate/LJVYZADRCV89">Genomic Data Science Spezialisierung</a><br><img src="/media/icons/certifications/coursera.svg" width="50" height="50" alt="" /></td>
        </tr></table>
        </marquee>

  - block: skills
    content:
      title: 'Soft Skills'
      text: ''
      # Choose a user to display skills from (a folder name within `content/authors/`)
      username: admin2_softskills
    design:
      columns: '3'
    

  - block: collection
    content:
      title:  Technologies
      filters:
        folders:
          - project
      text: 
        <h2> <i class="fa-solid fa-hammer"></i> Developer Tools </h2>
        <marquee behavior="alternate" direction="left" SCROLLAMOUNT="3">
          <table>
            <tr> 
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> GitHub </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> GitLab </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> PyPi </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> Maven </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> Anaconda </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> SonarQube </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> Docker </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> Jenkins </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> Azure </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
            </tr>
            <tr>
              <td> </td>  <td> </td>
              <td> <img src="/media/icons/devicon/github.svg" width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/gitlab.svg" width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/pypi.svg" width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/maven.svg" width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/anaconda.svg" width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/sonarqube.svg" width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/docker.svg" width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/jenkins.svg" width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/azure.svg" width=50 height=50 /> </td> <td> </td>
              <td> </td> 
            </tr>
          </table>
        </marquee>

        <h2> <i class="fa-solid fa-hammer"></i> DataScience Frameworks </h2>
        <marquee behavior="alternate" direction="left" SCROLLAMOUNT="3">
          <table>
            <tr> 
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> Pandas </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> Numpy </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> Scikit-Learn </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> MatplotLib </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> Pytest </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> Selenium </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> Pytorch </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> Quarkus </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> Spring </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> UML </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> OpenCV </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> OpenGL </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> Networkx </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
            </tr>
            <tr>
              <td> </td>  <td> </td>
              <td> <img src="/media/icons/devicon/pandas.svg"  width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/numpy.svg"  width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/sklearn.svg"  width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/matplotlib.svg"  width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/pytest.svg"  width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/selenium.svg"  width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/pytorch.svg"  width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/quarkus.svg"  width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/spring.svg"  width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/uml.svg"  width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/opencv.svg"  width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/opengl.svg"  width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/networkx.svg"  width=50 height=50 /> </td> <td> </td>
              <td> </td>
            </tr>
          </table>
        </marquee>

        <h2> <i class="fa-solid fa-hammer"></i> IDEs </h2>
        <marquee behavior="alternate" direction="left" SCROLLAMOUNT="3">
          <table>
            <tr> 
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> Spyder </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> VSCode </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> Eclipse </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> PyCharm </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> Jupyter </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> RStudio </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
            </tr>
            <tr>
              <td> </td>  <td> </td>
              <td> <img src="/media/icons/devicon/spyder.svg"  width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/vscode.svg"  width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/eclipse.svg"  width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/pycharm.svg"  width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/jupyter.svg"  width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/rstudio.svg"  width=50 height=50 /> </td> <td> </td>
              <td> </td>
            </tr>
          </table>
        </marquee>

        <h2> <i class="fa-solid fa-hammer"></i> Backend Tools & Frameworks </h2>
        <marquee behavior="alternate" direction="left" SCROLLAMOUNT="3">
          <table>
            <tr> 
              <td> Postman </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> MySQL </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> Filezilla </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> Putty </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
            </tr>
            <tr>
              <td> <img src="/media/icons/devicon/postman.svg"  width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/mysql.svg"  width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/filezilla.svg"  width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/putty.svg"  width=50 height=50 /> </td> <td> </td>
            </tr>
          </table>
        </marquee>

        <h2> <i class="fa-solid fa-hammer"></i> Operating Systems </h2>
        <marquee behavior="alternate" direction="left" SCROLLAMOUNT="3">
          <table>
            <tr> 
              <td> ubuntu </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> Linux </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> Windows </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
            </tr>
            <tr>
              <td> <img src="/media/icons/devicon/ubuntu.svg"  width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/linux.svg"  width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/windows.svg"  width=50 height=50 /> </td> <td> </td>
            </tr>
          </table>
        </marquee>
        
        <h2> <i class="fa-solid fa-hammer"></i> Hardware Frameworks & Tools </h2>
        <marquee behavior="alternate" direction="left" SCROLLAMOUNT="3">
          <table>
            <tr> 
              <td> arduino </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> atmel </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> embeddedc </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> ROS </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
            </tr>
            <tr>
              <td> <img src="/media/icons/devicon/arduino.svg"  width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/atmel.svg"  width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/embeddedc.svg"  width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/ros.svg"  width=50 height=50 /> </td> <td> </td>
            </tr>
          </table>
        </marquee>          

        <h2> <i class="fa-solid fa-hammer"></i> Design Tools</h2>
        <marquee behavior="alternate" direction="left" SCROLLAMOUNT="3">
          <table>
            <tr> 
              <td> LaTeX </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> Gimp </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> InkScape </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
              <td> KdenLive </td>
              <td> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; </td>
            </tr>
            <tr>
              <td> <img src="/media/icons/devicon/latex.svg"  width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/gimp.svg"  width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/inkscape.svg"  width=50 height=50 /> </td> <td> </td>
              <td> <img src="/media/icons/devicon/kdenlive.svg"  width=50 height=50 /> </td> <td> </td>
            </tr>
          </table>
        </marquee>


  - block: collection
    content:
      title:  
      text: <br><br><br><br>
      filters:
        folders:
          - project
    design:
      view: article-grid
      fill_image: false
      columns: 3
      background:
        color: black
        image:
          # Add your image background to `assets/media/`.
          filename: banner/cv_6.png
          filters:
            brightness: 1.0
          size: cover
          position: center
          parallax: false

  - block: features
    content:
      title:  
      text:  
      items:
        - name: 
          icon: devicon/anaconda
          icon_pack: custom
        - name: 
          icon: devicon/arduino
          icon_pack: custom
        - name: 
          icon: devicon/atmel
          icon_pack: custom
        - name: 
          icon: devicon/azure
          icon_pack: custom
        - name: 
          icon: devicon/cpp
          icon_pack: custom
        - name: 
          icon: devicon/docker
          icon_pack: custom
        - name: 
          icon: devicon/eclipse
          icon_pack: custom
        - name: 
          icon: devicon/embeddedc
          icon_pack: custom
        - name: 
          icon: devicon/filezilla
          icon_pack: custom
        - name: 
          icon: devicon/gimp
          icon_pack: custom
        - name: 
          icon: devicon/github
          icon_pack: custom
        - name: 
          icon: devicon/gitlab
          icon_pack: custom
        - name: 
          icon: devicon/golang
          icon_pack: custom
        - name: 
          icon: devicon/html
          icon_pack: custom
        - name: 
          icon: devicon/inkscape
          icon_pack: custom
        - name: 
          icon: devicon/java
          icon_pack: custom
        - name: 
          icon: devicon/jenkins
          icon_pack: custom
        - name: 
          icon: devicon/jupyter
          icon_pack: custom
        - name: 
          icon: devicon/kdenlive
          icon_pack: custom
        - name: 
          icon: devicon/latex
          icon_pack: custom
        - name: 
          icon: devicon/linux
          icon_pack: custom
        - name: 
          icon: devicon/matplotlib
          icon_pack: custom
        - name: 
          icon: devicon/maven
          icon_pack: custom
        - name: 
          icon: devicon/mysql
          icon_pack: custom
        - name: 
          icon: devicon/networkx
          icon_pack: custom
        - name: 
          icon: devicon/numpy
          icon_pack: custom
        - name: 
          icon: devicon/opencv
          icon_pack: custom
        - name: 
          icon: devicon/opengl
          icon_pack: custom
        - name: 
          icon: devicon/pandas
          icon_pack: custom
        - name: 
          icon: devicon/php
          icon_pack: custom
        - name: 
          icon: devicon/postman
          icon_pack: custom
        - name: 
          icon: devicon/putty
          icon_pack: custom
        - name: 
          icon: devicon/pycharm
          icon_pack: custom
        - name: 
          icon: devicon/pypi
          icon_pack: custom
        - name: 
          icon: devicon/pytest
          icon_pack: custom
        - name: 
          icon: devicon/python
          icon_pack: custom
        - name: 
          icon: devicon/pytorch
          icon_pack: custom
        - name: 
          icon: devicon/quarkus
          icon_pack: custom
        - name: 
          icon: devicon/r
          icon_pack: custom
        - name: 
          icon: devicon/ros
          icon_pack: custom
        - name: 
          icon: devicon/rstudio
          icon_pack: custom
        - name: 
          icon: devicon/selenium
          icon_pack: custom
        - name: 
          icon: devicon/sklearn
          icon_pack: custom
        - name: 
          icon: devicon/sonarqube
          icon_pack: custom
        - name: 
          icon: devicon/spring
          icon_pack: custom
        - name: 
          icon: devicon/spyder
          icon_pack: custom
        - name: 
          icon: devicon/sql
          icon_pack: custom
        - name: 
          icon: devicon/ubuntu
          icon_pack: custom
        - name: 
          icon: devicon/uml
          icon_pack: custom
        - name: 
          icon: devicon/vscode
          icon_pack: custom
        - name: 
          icon: devicon/windows
          icon_pack: custom
        - name: 
          icon: certifications/coursera
          icon_pack: custom
        - name: 
          icon: certifications/gitlab
          icon_pack: custom
        - name: 
          icon: certifications/hackerrank
          icon_pack: custom
        - name: 
          icon: certifications/istqb
          icon_pack: custom
        - name: 
          icon: certifications/microsoft
          icon_pack: custom
        - name: 
          icon: certifications/pmp
          icon_pack: custom
        - name: 
          icon: certifications/scrum
          icon_pack: custom
        - name: 
          icon: certifications/ubs
          icon_pack: custom
---
