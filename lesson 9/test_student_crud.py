import pytest
from models  import Student

def test_create_student(session):
    email = "student1@test.com"

    
    student = Student(email=email)
    session.add(student)
    session.commit()

    
    saved_student = session.query(Student).filter_by(email=email).first()
    assert saved_student is not None
    assert saved_student.email == email
    assert isinstance(saved_student.id, int)
    assert saved_student.id > 0

  
    assert session.query(Student).filter(Student.id == saved_student.id).count() == 1



def test_update_student_email(session):
    initial_email = "old@test.com"
    student = Student(email=initial_email)
    session.add(student)
    session.commit()

    
    student_to_update = session.query(Student).filter_by(email=initial_email).first()
    assert student_to_update is not None

 
    new_email = "updated@test.com"
    student_to_update.email = new_email
    session.commit()

    
    updated_student = session.query(Student).filter_by(email=new_email).first()
    assert updated_student is not None
    assert updated_student.email == new_email

  
    old_student = session.query(Student).filter_by(email=initial_email).first()
    assert old_student is None



def test_delete_student(session):
    email = "to_delete@test.com"
    student = Student(email=email)
    session.add(student)
    session.commit()

   
    student_id = student.id

  
    student_to_delete = session.query(Student).get(student_id)
    assert student_to_delete is not None
    session.delete(student_to_delete)
    session.commit()

    
    deleted_student = session.query(Student).get(student_id)
    assert deleted_student is None

  
    found_by_email = session.query(Student).filter_by(email=email).first()
    assert found_by_email is None