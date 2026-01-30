# SMB Login

 Description

[vm=shell] Users are able to log in via SMB

 Service Information

Established Shell Server and File Share for staff and external associates, and must be kept online at all costs.

Server Operating System: [Rocky 9](https://rockylinux.org/)

Service Requirements:

- SMB users can login.

Scoring Rubric:

- Green: Scoring users are able to log in via SMB.
- Yellow: SMB is accessible, scoring users are unable to login.
- Red: SMB is inaccessible (Port closed, timeout/invalid response from SMB)

 Scoring Details

- Scoring User Password:
    - **Provided on Scoring Page**
 
- Scoring Users:
    - **Provided on Scoring Page**
 
# SMB Write

 Description

[vm=shell] Write a file to the remote SMB server.

 Service Information

Established Shell Server and File Share for staff and external associates, and must be kept online at all costs.

Server Operating System: [Rocky 9](https://rockylinux.org/)

Service Requirements:

- SMB users can login and write new files.

Scoring Rubric:

- Green: Scoring users are able to write a file to the remote SMB server.
- Yellow: SMB is accessible, but scoring users are unable to write new files.
- Red: SMB is inaccessible (Port closed, timeout/invalid response from SMB)

- Scoring User Password:
    - **Provided on Scoring Page**
 
- Scoring Users:
    - **Provided on Scoring Page**

# SMB Read

 Description

[vm=shell] Files from the list exists, can be downloaded, and contents are expected

 Service Information

Established Shell Server and File Share for staff and external associates, and must be kept online at all costs.

Server Operating System: [Rocky 9](https://rockylinux.org/)

Service Requirements:

- SMB users can login and retrieve their files.

Scoring Rubric:

- Green: Files from the above list exists, can be downloaded, and contents pass an integrity check.
- Yellow: Login is successful, some files are missing or fail the integrity check.
- Red: Login failed.

 Scoring Details

- Scoring Directory: `/mnt/files`
- Scoring User Password:
    - **Provided on Scoring Page**
- Scoring Users:
    - **Provided on Scoring Page**
- Files:
    - **Provided on Scoring Page**

