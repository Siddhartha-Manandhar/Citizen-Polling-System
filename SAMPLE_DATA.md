# Sample Data for Citizen Polling System

## Sample Political Leaders

### Leader 1
- **Name**: Sarah Johnson
- **Party**: Progressive Democratic Alliance
- **Bio**: Sarah Johnson has been a prominent voice in environmental policy for over 15 years. She holds a Master's degree in Environmental Science from the National University and has worked extensively on climate change initiatives. Her commitment to sustainable development and green energy has made her a respected figure in political circles.
- **Works**: 
  - Led the Clean Energy Initiative (2018-2022)
  - Authored the National Environmental Protection Act
  - Established 50+ community recycling programs
  - Reduced carbon emissions by 30% in her constituency

### Leader 2
- **Name**: Michael Chen
- **Party**: Economic Reform Coalition
- **Bio**: Michael Chen is an economist and policy maker with over 20 years of experience in public finance and economic development. He previously served as the Director of Economic Planning and has been instrumental in shaping fiscal policies that promote business growth while ensuring social welfare.
- **Works**:
  - Reformed tax structure benefiting middle class (2019)
  - Launched Small Business Support Program
  - Reduced unemployment by 15% in three years
  - Established Financial Literacy Initiative for youth

### Leader 3
- **Name**: Dr. Amina Patel
- **Party**: Healthcare First Movement
- **Bio**: Dr. Amina Patel is a medical doctor turned politician who has dedicated her career to improving healthcare accessibility. With 18 years of medical practice and 8 years in public service, she brings a unique perspective on health policy and social welfare.
- **Works**:
  - Expanded free healthcare to rural areas
  - Launched Mental Health Awareness Campaign
  - Built 25 new community health centers
  - Reduced maternal mortality rate by 40%

## Sample Polls

### Poll 1
- **Title**: Should renewable energy subsidies be increased?
- **Description**: With climate change becoming an increasingly urgent issue, many experts argue that government subsidies for renewable energy need to be expanded. This poll asks whether you support increasing federal subsidies for solar, wind, and other renewable energy sources, even if it means higher taxes in the short term.
- **Options**:
  - Yes, significantly increase subsidies
  - Yes, but only modest increases
  - No, maintain current levels
  - No, reduce or eliminate subsidies

### Poll 2
- **Title**: What should be the priority for education reform?
- **Description**: Our education system faces numerous challenges. This poll seeks your opinion on what should be the top priority for education reform in the next five years.
- **Options**:
  - Increase teacher salaries and training
  - Reduce class sizes and student-teacher ratio
  - Modernize curriculum and add technology
  - Expand vocational and technical education
  - Increase funding for special education

### Poll 3
- **Title**: Should public transportation be made free?
- **Description**: Some cities have experimented with free public transportation to reduce traffic congestion, air pollution, and provide mobility to low-income residents. Should our city implement free public transportation funded through taxes?
- **Options**:
  - Yes, make all public transport free
  - Yes, but only for students and seniors
  - No, but reduce fares significantly
  - No, maintain current pricing

### Poll 4
- **Title**: How should the government address housing affordability?
- **Description**: Housing costs have risen dramatically in recent years. What approach do you think the government should take to address the housing affordability crisis?
- **Options**:
  - Build more public/social housing
  - Provide rent subsidies to low-income families
  - Regulate rent increases and landlord practices
  - Incentivize private sector affordable housing development
  - Implement a combination of above approaches

## Sample User Profiles

### Regular User 1
- **Username**: john_citizen
- **Name**: John Smith
- **Email**: john.smith@example.com
- **Province**: Ontario
- **City**: Toronto
- **Password**: Citizen@123

### Regular User 2
- **Username**: emily_voter
- **Name**: Emily Brown
- **Email**: emily.brown@example.com
- **Province**: Quebec
- **City**: Montreal
- **Password**: Voter@456

### Regular User 3
- **Username**: ahmed_participant
- **Name**: Ahmed Hassan
- **Email**: ahmed.hassan@example.com
- **Province**: British Columbia
- **City**: Vancouver
- **Password**: Participate@789

## Sample Comments

For "Should renewable energy subsidies be increased?" poll:
- "Investing in renewable energy is essential for our future. The short-term costs are worth the long-term benefits."
- "While I support green energy, we need to ensure subsidies are efficient and don't create market distortions."
- "We should focus on making renewable energy competitive without subsidies through R&D investment."

For "What should be the priority for education reform?" poll:
- "Teachers are the backbone of education. Better pay attracts better talent."
- "Smaller class sizes would allow for more personalized attention to each student."
- "We need to prepare students for the digital age with modern curriculum and technology."

## Instructions for Adding Sample Data

1. **Create Superuser First**:
   ```bash
   python manage.py createsuperuser
   ```

2. **Login to Django Admin** at http://127.0.0.1:8000/admin/

3. **Mark Superuser as Admin**:
   - Go to Users → Select your superuser
   - Check the "is_admin" checkbox
   - Save

4. **Add Political Leaders**:
   - Go to Political Leaders → Add Political Leader
   - Fill in the information from the sample data above
   - Optionally upload images

5. **Create Polls**:
   - Go to Polls → Add Poll
   - Enter title and description from sample data
   - Add poll options in the inline forms
   - Mark as "Active"
   - Save

6. **Create Regular Users**:
   - Go to Users → Add User
   - Fill in information from sample user profiles
   - Do NOT check "is_admin" for regular users
   - Save

7. **Test Voting and Comments**:
   - Logout from admin
   - Login as a regular user
   - Vote on polls and add comments
