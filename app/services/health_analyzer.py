from datetime import datetime, timedelta

class HealthAnalyzer:
    def __init__(self, user):
        self.user = user

    def calculate_load(self, daily_intake_mg):
        """Calculate Caffeine Load (mg/kg)."""
        if not self.user.weight or self.user.weight <= 0:
            return 0
        return round(daily_intake_mg / self.user.weight, 1)

    def predict_tolerance(self):
        """
        Predict individual tolerance limit (The 'Jitter Point').
        Factors: Weight, Sensitivity, Activity, Age, Habituation.
        """
        # 1. Base Capacity (Weight * 6mg/kg standard)
        base = self.user.weight * 6.0
        
        # 2. Sensitivity Factor
        sens_map = {'low': 1.2, 'normal': 1.0, 'high': 0.6}
        sens_factor = sens_map.get(self.user.sensitivity, 1.0)
        
        # 3. Activity Factor (Metabolism)
        act_map = {'low': 1.0, 'moderate': 1.1, 'high': 1.25}
        act_factor = act_map.get(self.user.activity_level, 1.0) # Model needs activity_level
        
        # 4. Age Factor (Metabolism slowing)
        age_factor = 1.0
        if self.user.age > 50:
            age_factor = 0.8
        elif self.user.age > 30:
            age_factor = 0.9
            
        # Total Predicted Tolerance
        tolerance = base * sens_factor * act_factor * age_factor
        return int(tolerance)

    def assess_risk(self, daily_intake_mg):
        """Determine risk level based on load and absolute intake."""
        load = self.calculate_load(daily_intake_mg)
        
        # Absolute limits
        if daily_intake_mg > 400:
            return "DANGEROUS", "You have exceeded the FDA recommended safe limit (400mg). Stop immediately."
        
        # Load-based limits (mg/kg)
        if load > 6.0:
            return "HIGH", f"Your load is {load} mg/kg. Heavy stimulation. Expect jitters and crash."
        elif load > 3.0:
            return "MODERATE", f"Your load is {load} mg/kg. Optimal performance zone for most users."
        else:
            return "LOW", f"Your load is {load} mg/kg. Mild stimulation."

    def predict_sleep_disruption(self, last_intake_time, daily_intake_mg):
        """Predict sleep disruption probability based on remaining biological load at bedtime."""
        if not last_intake_time:
            return 0, "No recent intake."

        if isinstance(last_intake_time, str):
            # If timestamp is string, ignore for now or parse
            return 0, "No reliable timing data."

        now = datetime.now()
        # Assume bedtime is 11 PM for now
        bedtime_hour = 23 
        bedtime = now.replace(hour=bedtime_hour, minute=0, second=0, microsecond=0)
        
        # Calculate time until bedtime
        hours_until_bed = (bedtime - last_intake_time).total_seconds() / 3600
        
        # If intake is AFTER bedtime
        if hours_until_bed < 0:
             return 99, "Intake likely post-bedtime. Sleep destruction imminent."
             
        # Half-life calculation (approx 5 hours)
        # Remaining = Initial * (0.5 ^ (Time / HalfLife))
        # But for 'daily_intake_mg', that's the TOTAL. 
        # For simplicity, we assume the 'last_intake' carries the biggest risk,
        # OR we just estimate that 50% of the daily total is still active if taken recently.
        # Better heuristic: If it's late, assume the LAST drink is the problem.
        # But better: Calculate remaining of the *Total Daily* assuming an average decay?
        # A simple robust model: Calculate remaining amount of the *Last Dose*?
        # We don't have the size of the last dose here easily without querying.
        # Let's assume the TOTAL daily intake decays from the *average* time? No, that's messy.
        
        # Let's use the LAST INTAKE TIME to decay the ENTIRE daily load? 
        # Worst case scenario: You drank ALL of it at the last time. 
        # This is a safe "conservative" estimate.
        
        half_life = 5.0
        remaining_at_bedtime = daily_intake_mg * (0.5 ** (hours_until_bed / half_life))
        
        if remaining_at_bedtime > 100:
            return 95, f"High Risk: ~{int(remaining_at_bedtime)}mg active at bedtime."
        elif remaining_at_bedtime > 50:
            return 60, f"Moderate Risk: ~{int(remaining_at_bedtime)}mg active at bedtime."
        elif hours_until_bed < 6:
            return 40, "Caution: Intake was close to bedtime."
        else:
            return 10, "Low Risk. Most caffeine should be metabolized."

    def generate_advice(self, daily_intake_mg):
        """Generate actionable advice string."""
        load = self.calculate_load(daily_intake_mg)
        cutoff_hour = 14 # 2 PM default
        
        advice = []
        
        if self.user.sensitivity == 'high':
             advice.append("Sensitivity High: Cut off intake by 12:00 PM.")
        else:
             advice.append("Standard Cutoff: Stop by 2:00 PM for clean sleep.")
             
        if load < 3.0:
            advice.append(f"You have room for {(3.0 - load) * self.user.weight:.0f}mg more to hit peak focus.")
        elif load > 6.0:
            advice.append("Hydrate heavily. Do not consume more.")
            
        return advice
