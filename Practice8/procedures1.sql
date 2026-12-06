CREATE OR REPLACE PROCEDURE add_contacts (
    p_name (VARCHAR 20),
    p_phone (VARCHAR 10)
)
 language plpsql
as $$
BEGIN 
    INSERT INTO CONTACTS (name,phone)
    VALUES (p_name,p_phone);
END;
$$;


CREATE OR REPLACE FUNCTION get_contacts()
returns table (id int , name varchar)
language plpsql 
as $$
begin 
    select c.id, c.name from contacts 
end;
$$;


create or replace PROCEDURe sb (
    p_name (varchar 10),
    p_phone( varchar 10)
)
laguahe plpsql 
as $$
begin
    insert into contacts (name,phone)
    values(p_name,p_phone)
end;
$$;

create or replace function 