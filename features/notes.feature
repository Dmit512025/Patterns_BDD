Feature: Notes API Management
  As a user
  I want to manage notes via API
  So that I can store and retrieve information

  Background:
    Given the API is available

  @create
  Scenario: Successfully create a note with valid data
    Given I have a valid note payload
    When I send a request to create the note
    Then the response status code should be 200
    And the response should contain the note title

  @create
  Scenario: Fail to create a note with invalid data (missing title)
    Given I have an invalid note payload without title
    When I send a request to create the note
    Then the response status code should be 400

  @get_all
  Scenario: Get all notes when list is empty
    Given the notes list is empty
    When I send a request to get all notes
    Then the response status code should be 200
    And the response body should be an empty list

  @get_all
  Scenario: Get all notes when notes exist
    Given there are existing notes
    When I send a request to get all notes
    Then the response status code should be 200
    And the response should contain a list of notes

  @get_one
  Scenario: Get a note by valid ID
    Given I have a created note
    When I send a request to get the note by its ID
    Then the response status code should be 200
    And the response should contain the correct note title

  @get_one
  Scenario: Get a note by invalid ID
    Given I have a non-existent note ID
    When I send a request to get the note by its ID
    Then the response status code should be 404

  @update
  Scenario: Update a note with valid ID
    Given I have a created note
    And I have a valid update payload
    When I send a request to update the note by its ID
    Then the response status code should be 200
    And the response should contain the updated title

  @update
  Scenario: Fail to update a note with invalid ID
    Given I have a non-existent note ID
    And I have a valid update payload
    When I send a request to update the note by its ID
    Then the response status code should be 404

  @delete
  Scenario: Delete a note with valid ID
    Given I have a created note
    When I send a request to delete the note by its ID
    Then the response status code should be 200
    And the note should no longer exist

  @delete
  Scenario: Fail to delete a note with invalid ID
    Given I have a non-existent note ID
    When I send a request to delete the note by its ID
    Then the response status code should be 404